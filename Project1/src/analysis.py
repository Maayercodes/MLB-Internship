"""
Geometric analysis and slot occupancy decision module.

Supports three selectable decision methods:
  - "yolo": occupied only if a YOLO vehicle center lies inside the slot polygon.
  - "opencv": occupied only if edge density or contour area inside the eroded
              slot mask exceeds thresholds.
  - "combined": occupied if YOLO center is inside the slot, otherwise falls back
                to OpenCV edge density and contour area.
"""

import cv2
import numpy as np

import config


def _eroded_slot_mask(shape_hw, points):
    """Create a binary mask for a slot polygon and erode it to reduce edge bleed from neighboring cars."""
    h, w = shape_hw
    mask = np.zeros((h, w), dtype=np.uint8)
    pts = np.array(points, dtype=np.int32)
    cv2.fillPoly(mask, [pts], 255)

    kernel = np.ones(config.SLOT_ERODE_KERNEL_SIZE, dtype=np.uint8)
    eroded = cv2.erode(mask, kernel, iterations=config.SLOT_ERODE_ITERATIONS)
    return eroded


def _compute_opencv_metrics(closed_edges, eroded_mask):
    """Compute edge density and significant contour area ratio inside eroded_mask."""
    mask_area = int(np.count_nonzero(eroded_mask))
    if mask_area == 0:
        return 0.0, 0.0

    roi_edges = cv2.bitwise_and(closed_edges, eroded_mask)
    edge_density = float(np.count_nonzero(roi_edges)) / mask_area

    contours, _ = cv2.findContours(roi_edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    sig_area = sum(
        cv2.contourArea(c)
        for c in contours
        if cv2.contourArea(c) >= config.MIN_CONTOUR_AREA
    )
    contour_ratio = float(sig_area) / mask_area
    return edge_density, contour_ratio


def analyze_slots(image, slots, detections, closed_edges, method="combined"):
    """Classify each parking slot as occupied or vacant.

    Args:
        image: Original BGR image.
        slots: List of slot dicts from slots.json (each has "id" and "points").
        detections: List of YOLO vehicle detections (each has "center").
        closed_edges: Morphologically closed Canny edge image.
        method: "yolo", "opencv", or "combined".

    Returns:
        (slot_results, summary)
    """
    if method not in ("yolo", "opencv", "combined"):
        raise ValueError(f"Unknown method '{method}'. Choose 'yolo', 'opencv', or 'combined'.")

    h, w = image.shape[:2]
    slot_results = []

    for slot in slots:
        pts = np.array(slot["points"], dtype=np.int32)

        # Check 1: Is any YOLO vehicle center inside this slot polygon?
        yolo_hit = any(
            cv2.pointPolygonTest(pts, det["center"], False) >= 0
            for det in detections
        )

        # Check 2: OpenCV edge density and contour area inside eroded slot mask
        eroded_mask = _eroded_slot_mask((h, w), slot["points"])
        edge_density, contour_ratio = _compute_opencv_metrics(closed_edges, eroded_mask)
        opencv_hit = (
            edge_density >= config.EDGE_DENSITY_THRESHOLD
            or contour_ratio >= config.CONTOUR_AREA_RATIO_THRESHOLD
        )

        # Final decision based on selected method
        if method == "yolo":
            occupied = yolo_hit
            reason = "yolo" if yolo_hit else "vacant"
        elif method == "opencv":
            occupied = opencv_hit
            reason = "opencv" if opencv_hit else "vacant"
        else:  # combined
            if yolo_hit:
                occupied = True
                reason = "yolo"
            elif opencv_hit:
                occupied = True
                reason = "opencv"
            else:
                occupied = False
                reason = "vacant"

        slot_results.append({
            "id": slot["id"],
            "points": slot["points"],
            "occupied": occupied,
            "reason": reason,
            "edge_density": edge_density,
            "contour_ratio": contour_ratio,
        })

    occupied_count = sum(1 for s in slot_results if s["occupied"])
    total_count = len(slot_results)
    occupancy_pct = (100.0 * occupied_count / total_count) if total_count > 0 else 0.0
    summary = {
        "total": total_count,
        "occupied": occupied_count,
        "vacant": total_count - occupied_count,
        "occupancy_pct": occupancy_pct,
    }
    return slot_results, summary


def draw_results(image, slot_results, summary):
    """Draw red/green slot polygons and total/occupied/vacant/occupancy% counts on image."""
    annotated = image.copy()

    for slot in slot_results:
        pts = np.array(slot["points"], dtype=np.int32)
        color = config.COLOR_OCCUPIED if slot["occupied"] else config.COLOR_VACANT
        cv2.polylines(annotated, [pts], isClosed=True, color=color, thickness=2)

        cx = int(np.mean(pts[:, 0]))
        cy = int(np.mean(pts[:, 1]))
        cv2.putText(
            annotated,
            str(slot["id"]),
            (cx - 8, cy + 5),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.45,
            color,
            1,
            cv2.LINE_AA,
        )

    # Summary banner at top-left
    occ_pct = summary.get(
        "occupancy_pct",
        (100.0 * summary["occupied"] / summary["total"]) if summary["total"] > 0 else 0.0,
    )
    banner = (
        f"Total: {summary['total']}  |  "
        f"Occupied: {summary['occupied']}  |  "
        f"Vacant: {summary['vacant']}  |  "
        f"Occupancy: {occ_pct:.1f}%"
    )
    cv2.rectangle(annotated, (10, 10), (660, 46), (0, 0, 0), -1)
    cv2.putText(
        annotated,
        banner,
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2,
        cv2.LINE_AA,
    )
    return annotated


if __name__ == "__main__":
    from slots import load_slots
    from preprocessing import preprocess_image, save_preprocessing_outputs
    from detection import load_model, detect_vehicles

    sample_images = sorted(config.INPUT_DIR.glob("*.jpg"))
    sample_path = sample_images[0]
    img = cv2.imread(str(sample_path))

    slots = load_slots()
    prep = preprocess_image(img)
    save_preprocessing_outputs(prep, sample_path.stem)

    model = load_model()
    detections = detect_vehicles(model, img)

    slot_results, summary = analyze_slots(
        img, slots, detections, prep["closed"], method="combined"
    )
    annotated = draw_results(img, slot_results, summary)

    out_path = config.OUTPUT_DIR / f"{sample_path.stem}_result.jpg"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(out_path), annotated)

    yolo_cnt = sum(1 for s in slot_results if s["reason"] == "yolo")
    opencv_cnt = sum(1 for s in slot_results if s["reason"] == "opencv")
    print(f"Image: {sample_path.name}")
    print(f"Summary: Total={summary['total']}, Occupied={summary['occupied']} "
          f"(YOLO={yolo_cnt}, OpenCV={opencv_cnt}), Vacant={summary['vacant']}")
    print(f"Saved result image: {out_path}")
