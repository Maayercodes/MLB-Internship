"""
Main pipeline for the Smart Parking Lot Occupancy Analyzer.

1. Loads base slot polygons from data/slots.json (and generates it if missing).
2. Aligns slots to each image using ORB + RANSAC against the reference image
   (2012-12-07_19_57_28.jpg), without using any XML labels or contours.
3. Saves aligned slot previews, annotated results, Canny edges, and morphology
   images to outputs/ using config.DEFAULT_METHOD.
4. Evaluates all three decision methods ("yolo", "opencv", "combined").
   Supports running on the default data/input/ folder or a separate folder
   such as data/new_test/ via --input-dir.
"""

import argparse
from pathlib import Path

import cv2

import config
from analysis import analyze_slots, draw_results
from detection import detect_vehicles, load_model
from evaluation import evaluate_image, summarize_metrics
from preprocessing import preprocess_image, save_preprocessing_outputs
from slots import (
    align_slots_to_image,
    generate_slots_from_best_xml,
    load_slots,
    parse_xml_spaces,
    save_slots_preview,
)


def run_pipeline(input_dir=config.INPUT_DIR, output_dir=config.OUTPUT_DIR):
    """Run slot alignment, preprocessing, detection, analysis, and evaluation on input_dir."""
    input_dir = Path(input_dir)
    output_dir = Path(output_dir)

    if not config.SLOTS_FILE.exists():
        generate_slots_from_best_xml()

    base_slots = load_slots()
    ref_image = cv2.imread(str(config.REFERENCE_IMAGE_PATH))
    if ref_image is None:
        raise FileNotFoundError(f"Reference image not found: {config.REFERENCE_IMAGE_PATH}")

    model = load_model()
    ref_detections = detect_vehicles(model, ref_image)
    secondary_ref = None  # Will store (img, slots, detections, name) for a shifted ref

    image_paths = sorted(input_dir.glob("*.jpg"))
    if not image_paths:
        raise FileNotFoundError(f"No .jpg files found in {input_dir}")

    # Check if we are running on the default dataset (tuning/test split) or a separate folder
    is_default_input = (input_dir.resolve() == config.INPUT_DIR.resolve())

    labelled_stems = []
    excluded_stems = []
    for img_path in image_paths:
        xml_path = img_path.with_suffix(".xml")
        if xml_path.exists() and len(parse_xml_spaces(xml_path)) > 0:
            labelled_stems.append(img_path.stem)
        else:
            excluded_stems.append(img_path.stem)

    if is_default_input:
        tuning_stems = set(labelled_stems[:config.TUNING_IMAGE_COUNT])
        test_stems = set(labelled_stems[config.TUNING_IMAGE_COUNT:])
    else:
        tuning_stems = set()
        test_stems = set(labelled_stems)

    methods = ("yolo", "opencv", "combined")
    stats_tuning = {m: [] for m in methods}
    stats_test = {m: [] for m in methods}

    print(f"Running pipeline on: {input_dir}")
    print(f"Images={len(image_paths)} (Tuning={len(tuning_stems)}, "
          f"Test={len(test_stems)}, Excluded={len(excluded_stems)})\n")

    for img_path in image_paths:
        img = cv2.imread(str(img_path))
        if img is None:
            print(f"[WARNING] Could not read {img_path.name}, skipping.")
            continue

        prep = preprocess_image(img)
        save_preprocessing_outputs(prep, img_path.stem, output_dir=output_dir)
        detections = detect_vehicles(model, img)

        # Align slots.json to this image using CLAHE + ORB + RANSAC (no XML used)
        if img_path.resolve() == config.REFERENCE_IMAGE_PATH.resolve():
            aligned_slots = base_slots
            align_info = {"aligned": True, "kept_original": True, "dx": 0.0, "dy": 0.0, "inliers": len(base_slots)}
        else:
            aligned_slots, align_info = align_slots_to_image(
                ref_image,
                img,
                base_slots,
                image_name=img_path.name,
                ref_detections=ref_detections,
                target_detections=detections,
                warn_on_fail=(secondary_ref is None),
            )

            # Save a successfully shifted image (e.g. Jan 2013) as a second reference
            if align_info.get("aligned") and not align_info.get("kept_original") and secondary_ref is None:
                if abs(align_info.get("dx", 0.0)) > 60 or abs(align_info.get("dy", 0.0)) > 30:
                    secondary_ref = (img.copy(), aligned_slots, detections, img_path.name)

            # If primary reference failed and we have a second reference, try aligning to it
            if not align_info.get("aligned") and secondary_ref is not None:
                sec_img, sec_slots, sec_dets, sec_name = secondary_ref
                aligned_slots, align_info = align_slots_to_image(
                    sec_img,
                    img,
                    sec_slots,
                    image_name=f"{img_path.name} via {sec_name}",
                    ref_detections=sec_dets,
                    target_detections=detections,
                    warn_on_fail=True,
                )

        # Save aligned slot preview for every image
        save_slots_preview(
            img_path,
            aligned_slots,
            output_dir / f"{img_path.stem}_aligned_slots.jpg",
        )

        # Save annotated output using the chosen default method
        default_results, default_summary = analyze_slots(
            img, aligned_slots, detections, prep["closed"], method=config.DEFAULT_METHOD
        )
        annotated = draw_results(img, default_results, default_summary)
        out_path = output_dir / f"{img_path.stem}_result.jpg"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(out_path), annotated)

        yolo_cnt = sum(1 for s in default_results if s["reason"] == "yolo")
        opencv_cnt = sum(1 for s in default_results if s["reason"] == "opencv")
        shift_str = (
            f"shift=({align_info['dx']:+.1f},{align_info['dy']:+.1f})px"
            if align_info.get("aligned")
            else "shift=FALLBACK"
        )
        print(f"{img_path.name} [{shift_str}]: Total={default_summary['total']}, "
              f"Occupied={default_summary['occupied']} (YOLO={yolo_cnt}, OpenCV={opencv_cnt}), "
              f"Vacant={default_summary['vacant']}, "
              f"Occupancy={default_summary['occupancy_pct']:.1f}%")

        xml_path = img_path.with_suffix(".xml")
        if not xml_path.exists():
            continue

        for m in methods:
            res_m, _ = analyze_slots(img, aligned_slots, detections, prep["closed"], method=m)
            img_eval = evaluate_image(xml_path, res_m)
            if img_path.stem in tuning_stems:
                stats_tuning[m].append(img_eval)
            elif img_path.stem in test_stems:
                stats_test[m].append(img_eval)

    print("\n--- Excluded from evaluation (0-space XML or no XML) ---")
    print(", ".join(excluded_stems) if excluded_stems else "None")

    splits = []
    if tuning_stems:
        splits.append((f"TUNING SET ({len(tuning_stems)} images)", stats_tuning))
    if test_stems:
        label = f"TEST SET ({len(test_stems)} images)" if is_default_input else f"EVALUATION ({len(test_stems)} images)"
        splits.append((label, stats_test))

    for split_name, split_stats in splits:
        print(f"\n=== {split_name} ===")
        for m in methods:
            s = summarize_metrics(split_stats[m])
            print(f"  Method '{m:8s}': Accuracy={s['accuracy']*100:6.2f}% "
                  f"({s['tp']+s['tn']}/{s['slots_evaluated']}) | "
                  f"FP={s['fp']} | FN={s['fn']} | "
                  f"Skipped(no label)={s['slots_skipped_no_label']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Smart Parking Lot Occupancy Analyzer")
    parser.add_argument(
        "--input-dir",
        type=str,
        default=str(config.INPUT_DIR),
        help="Folder containing input .jpg (and optional .xml) files (e.g. data/new_test)",
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default=str(config.OUTPUT_DIR),
        help="Folder to save annotated outputs, edges, morphology, and aligned slot previews",
    )
    args = parser.parse_args()
    run_pipeline(input_dir=args.input_dir, output_dir=args.output_dir)
