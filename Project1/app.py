"""
Gradio web UI for the Smart Parking Lot Occupancy Analyzer.
Reuses the existing pipeline in src/ without changing any logic or settings.
"""

import sys
from pathlib import Path

import cv2
import gradio as gr

# Allow importing existing modules from src/
SRC_DIR = Path(__file__).resolve().parent / "src"
sys.path.insert(0, str(SRC_DIR))

import config
from analysis import analyze_slots, draw_results
from detection import detect_vehicles, load_model, save_detection_preview
from preprocessing import preprocess_image
from slots import align_slots_to_image, generate_slots_from_best_xml, load_slots

# Load shared resources once at startup
if not config.SLOTS_FILE.exists():
    generate_slots_from_best_xml()

BASE_SLOTS = load_slots()
REF_IMAGE = cv2.imread(str(config.REFERENCE_IMAGE_PATH))
if REF_IMAGE is None:
    raise FileNotFoundError(f"Reference image not found: {config.REFERENCE_IMAGE_PATH}")

MODEL = load_model()
REF_DETECTIONS = detect_vehicles(MODEL, REF_IMAGE)


def _render_stat_cards(total="-", occupied="-", vacant="-", occupancy_pct="-"):
    """Render four clean HTML stat cards for Total, Occupied (red), Vacant (green), and Occupancy %."""
    return f"""
    <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-bottom: 10px;">
      <div style="background: #1e293b; color: #f8fafc; border-radius: 10px; padding: 14px; text-align: center; border: 1px solid #334155;">
        <div style="font-size: 13px; opacity: 0.85;">Total Slots</div>
        <div style="font-size: 28px; font-weight: 700; margin-top: 4px;">{total}</div>
      </div>
      <div style="background: #3f1518; color: #fecaca; border-radius: 10px; padding: 14px; text-align: center; border: 1px solid #dc2626;">
        <div style="font-size: 13px; opacity: 0.9;">Occupied</div>
        <div style="font-size: 28px; font-weight: 700; margin-top: 4px; color: #f87171;">{occupied}</div>
      </div>
      <div style="background: #103320; color: #bbf7d0; border-radius: 10px; padding: 14px; text-align: center; border: 1px solid #16a34a;">
        <div style="font-size: 13px; opacity: 0.9;">Vacant</div>
        <div style="font-size: 28px; font-weight: 700; margin-top: 4px; color: #4ade80;">{vacant}</div>
      </div>
      <div style="background: #1e293b; color: #e2e8f0; border-radius: 10px; padding: 14px; text-align: center; border: 1px solid #475569;">
        <div style="font-size: 13px; opacity: 0.85;">Occupancy %</div>
        <div style="font-size: 28px; font-weight: 700; margin-top: 4px; color: #38bdf8;">{occupancy_pct}</div>
      </div>
    </div>
    """


def analyze_parking_image(rgb_image):
    """Run the existing parking lot pipeline on an uploaded RGB image."""
    if rgb_image is None:
        return (
            _render_stat_cards(),
            None,
            "Please upload a PKLot UFPR04 image or click one of the examples on the left.",
            None,
            None,
            None,
            None,
            None,
        )

    # Gradio provides RGB images; convert to BGR for OpenCV and YOLO
    bgr_image = cv2.cvtColor(rgb_image, cv2.COLOR_RGB2BGR)

    prep = preprocess_image(bgr_image)
    detections = detect_vehicles(MODEL, bgr_image)

    aligned_slots, align_info = align_slots_to_image(
        REF_IMAGE,
        bgr_image,
        BASE_SLOTS,
        image_name="uploaded_image",
        ref_detections=REF_DETECTIONS,
        target_detections=detections,
        warn_on_fail=False,
    )

    slot_results, summary = analyze_slots(
        bgr_image,
        aligned_slots,
        detections,
        prep["closed"],
        method=config.DEFAULT_METHOD,
    )
    annotated_bgr = draw_results(bgr_image, slot_results, summary)
    annotated_rgb = cv2.cvtColor(annotated_bgr, cv2.COLOR_BGR2RGB)

    # Reuse save_detection_preview from src/detection.py for the YOLO step image
    det_preview_path = save_detection_preview(
        bgr_image,
        detections,
        aligned_slots,
        output_path=config.OUTPUT_DIR / "ui_detection_preview.jpg",
    )
    det_preview_bgr = cv2.imread(str(det_preview_path))
    det_preview_rgb = cv2.cvtColor(det_preview_bgr, cv2.COLOR_BGR2RGB)

    stats_html = _render_stat_cards(
        total=summary["total"],
        occupied=summary["occupied"],
        vacant=summary["vacant"],
        occupancy_pct=f"{summary['occupancy_pct']:.1f}%",
    )

    if not align_info.get("aligned"):
        align_msg = (
            f"**Warning:** Slot alignment failed (good matches: {align_info.get('good_matches', 0)}, "
            f"inliers: {align_info.get('inliers', 0)}). Using unshifted `slots.json` polygons — "
            "results may be inaccurate if the camera shifted or the image is not from PKLot UFPR04."
        )
    elif align_info.get("kept_original"):
        align_msg = "Alignment: matched reference layout (shift < 10 px, kept original slots)."
    else:
        align_msg = (
            f"Alignment: shifted by ({align_info['dx']:+.1f}, {align_info['dy']:+.1f}) px "
            f"({align_info['inliers']} RANSAC inliers)."
        )

    return (
        stats_html,
        annotated_rgb,
        align_msg,
        rgb_image,
        prep["clahe"],
        prep["edges"],
        prep["closed"],
        det_preview_rgb,
    )


EXAMPLES = [
    [str(config.NEW_TEST_DIR / "2012-12-14_09_05_04.jpg")],
    [str(config.NEW_TEST_DIR / "2012-12-26_15_40_11.jpg")],
    [str(config.NEW_TEST_DIR / "2013-01-21_09_45_05.jpg")],
]

with gr.Blocks(title="Smart Parking Lot Occupancy Analyzer") as demo:
    gr.Markdown(
        "# Smart Parking Lot Occupancy Analyzer\n"
        "Upload a parking lot image to classify each of the 28 parking spaces as occupied (red) or vacant (green). "
        "**Note:** Only **PKLot UFPR04** camera images are supported."
    )

    with gr.Tabs():
        with gr.Tab("Result"):
            with gr.Row():
                with gr.Column(scale=1):
                    input_img = gr.Image(type="numpy", label="Upload PKLot UFPR04 Image")
                    analyze_btn = gr.Button("Analyze Parking Lot", variant="primary")
                    gr.Examples(
                        examples=EXAMPLES,
                        inputs=input_img,
                        label="Sample Images (from data/new_test)",
                    )

                with gr.Column(scale=2):
                    stats_html = gr.HTML(_render_stat_cards())
                    output_img = gr.Image(
                        type="numpy",
                        label="Annotated Result (Red = Occupied, Green = Vacant)",
                        height=520,
                    )
                    align_status = gr.Markdown("Upload an image and click **Analyze Parking Lot**.")

        with gr.Tab("Processing Steps"):
            gr.Markdown("Each stage of the pipeline on the currently analyzed image:")
            with gr.Row():
                with gr.Column():
                    step_orig = gr.Image(type="numpy", label="1. Original Image")
                    gr.Markdown("Raw input image converted from RGB to BGR for OpenCV and YOLO.")
                with gr.Column():
                    step_clahe = gr.Image(type="numpy", label="2. CLAHE Enhanced")
                    gr.Markdown("Grayscale image enhanced with CLAHE to balance shadows and bright sunlight.")
            with gr.Row():
                with gr.Column():
                    step_edges = gr.Image(type="numpy", label="3. Canny Edges")
                    gr.Markdown("Gaussian-blurred image passed through Canny edge detection (90, 210).")
                with gr.Column():
                    step_morph = gr.Image(type="numpy", label="4. Morphological Closing")
                    gr.Markdown("Small gaps in Canny edges connected using a 3x3 morphological closing kernel.")
            with gr.Row():
                with gr.Column():
                    step_yolo = gr.Image(type="numpy", label="5. YOLO Vehicle Detections")
                    gr.Markdown("Pretrained `yolo26s.pt` vehicle bounding boxes, box centers, and aligned slot polygons.")

        with gr.Tab("How It Works"):
            gr.Markdown(
                "### Pipeline Overview\n"
                "1. **Slot Layout (`src/slots.py`):** Loads the 28 reference polygons from `data/slots.json`.\n"
                "2. **Camera-Shift Alignment (`src/slots.py`):** Applies CLAHE, masks out detected vehicles, and uses ORB + RANSAC (`cv2.estimateAffinePartial2D`) to align slots if the camera shifted by at least 10 px.\n"
                "3. **Preprocessing (`src/preprocessing.py`):** Runs grayscale conversion, CLAHE, Gaussian blur (`9x9`), Canny edge detection (`90, 210`), and morphological closing (`3x3`).\n"
                "4. **Vehicle Detection (`src/detection.py`):** Runs `yolo26s.pt` on CPU (`imgsz=1280`, `conf=0.15`) for car, motorcycle, bus, and truck classes.\n"
                "5. **Occupancy Decision (`src/analysis.py`):** Marks a slot occupied if a YOLO vehicle center lies inside the polygon, or falls back to edge density and contour area inside the eroded slot mask."
            )

    analyze_btn.click(
        fn=analyze_parking_image,
        inputs=input_img,
        outputs=[
            stats_html,
            output_img,
            align_status,
            step_orig,
            step_clahe,
            step_edges,
            step_morph,
            step_yolo,
        ],
    )


if __name__ == "__main__":
    demo.launch()
