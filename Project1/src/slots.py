"""
Parking slot boundary management.

Supports:
1. Automatically generating data/slots.json from the XML file with the most
   parking spaces (and warning if other XML files have different counts).
2. A manual 4-point click tool using OpenCV as an alternative way to define slots.
3. Saving a visual preview of the slot polygons and their IDs.
"""

import json
import xml.etree.ElementTree as ET
from pathlib import Path

import cv2
import numpy as np

import config


def parse_xml_spaces(xml_path):
    """Parse all <space> elements from a PKLot XML file.

    Returns a list of dicts with keys:
      - "id": space ID string
      - "points": list of [x, y] integer coordinates
      - "occupied": 0, 1, or None if the attribute is missing
    """
    tree = ET.parse(xml_path)
    root = tree.getroot()

    spaces = []
    for space_elem in root.findall("space"):
        space_id = space_elem.get("id", str(len(spaces) + 1))

        # Some XML spaces may not have an "occupied" attribute
        occ_raw = space_elem.get("occupied")
        occupied = int(occ_raw) if occ_raw in ("0", "1") else None

        contour_elem = space_elem.find("contour")
        if contour_elem is None:
            continue

        points = []
        for pt in contour_elem.findall("point"):
            x = int(float(pt.get("x")))
            y = int(float(pt.get("y")))
            points.append([x, y])

        if len(points) >= 3:
            spaces.append({
                "id": space_id,
                "points": points,
                "occupied": occupied,
            })

    return spaces


def generate_slots_from_best_xml(input_dir=config.INPUT_DIR, output_json=config.SLOTS_FILE):
    """Select the XML file with the most spaces and save its slot polygons to JSON.

    Ground-truth occupancy labels are NOT saved to slots.json so that predictions
    never use labels. Warns if any other XML files have a different space count.
    """
    xml_files = sorted(Path(input_dir).glob("*.xml"))
    if not xml_files:
        raise FileNotFoundError(f"No XML files found in {input_dir}")

    file_counts = {}
    parsed_by_file = {}
    for xml_path in xml_files:
        spaces = parse_xml_spaces(xml_path)
        parsed_by_file[xml_path] = spaces
        file_counts[xml_path.name] = len(spaces)

    # Pick the XML file that has the largest number of parking spaces
    best_xml = max(xml_files, key=lambda p: len(parsed_by_file[p]))
    best_count = len(parsed_by_file[best_xml])

    # Warn if any other XML files differ in space count
    differing = {name: cnt for name, cnt in file_counts.items() if cnt != best_count}
    if differing:
        print(f"[WARNING] Selected '{best_xml.name}' ({best_count} spaces), "
              f"but {len(differing)} other XML file(s) have a different count:")
        for name, cnt in differing.items():
            print(f"  - {name}: {cnt} spaces")
    else:
        print(f"All {len(xml_files)} XML files have {best_count} parking spaces.")

    # Save only id and polygon points (no labels)
    slots_data = {
        "source_xml": best_xml.name,
        "slots": [
            {"id": s["id"], "points": s["points"]}
            for s in parsed_by_file[best_xml]
        ],
    }

    output_json = Path(output_json)
    output_json.parent.mkdir(parents=True, exist_ok=True)
    with open(output_json, "w", encoding="utf-8") as f:
        json.dump(slots_data, f, indent=2)

    print(f"Saved {len(slots_data['slots'])} slots from '{best_xml.name}' to {output_json}")
    return slots_data["slots"], best_xml, differing


def load_slots(slots_file=config.SLOTS_FILE):
    """Load parking slot definitions from data/slots.json."""
    with open(slots_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["slots"]


def build_static_mask(shape_hw, detections):
    """Create a mask (255 = static background, 0 = detected vehicles)."""
    h, w = shape_hw
    mask = np.full((h, w), 255, dtype=np.uint8)
    for det in detections:
        x1, y1, x2, y2 = det["bbox"]
        cv2.rectangle(mask, (max(0, x1), max(0, y1)), (min(w, x2), min(h, y2)), 0, -1)
    return mask


def align_slots_to_image(
    ref_image,
    target_image,
    slots,
    image_name="",
    ref_detections=None,
    target_detections=None,
    warn_on_fail=True,
):
    """Align slot polygons from ref_image to target_image using CLAHE + ORB + RANSAC.

    Uses only image appearance (and optional YOLO vehicle masks to ignore moving
    cars); never uses XML labels or contours. If the shift is smaller than
    ORB_MIN_SHIFT_PX or too few good matches/inliers are found, keeps slots unchanged.
    """
    clahe = cv2.createCLAHE(
        clipLimit=config.CLAHE_CLIP_LIMIT,
        tileGridSize=config.CLAHE_TILE_GRID_SIZE,
    )
    ref_gray = clahe.apply(cv2.cvtColor(ref_image, cv2.COLOR_BGR2GRAY))
    tgt_gray = clahe.apply(cv2.cvtColor(target_image, cv2.COLOR_BGR2GRAY))

    ref_mask = build_static_mask(ref_gray.shape, ref_detections) if ref_detections else None
    tgt_mask = build_static_mask(tgt_gray.shape, target_detections) if target_detections else None

    orb = cv2.ORB_create(nfeatures=config.ORB_NFEATURES)
    kp1, des1 = orb.detectAndCompute(ref_gray, ref_mask)
    kp2, des2 = orb.detectAndCompute(tgt_gray, tgt_mask)

    if des1 is None or des2 is None or len(kp1) < 2 or len(kp2) < 2:
        if warn_on_fail:
            print(f"[WARNING] {image_name}: Too few ORB keypoints; keeping original slots.")
        return slots, {"aligned": False, "good_matches": 0, "inliers": 0}

    matcher = cv2.BFMatcher(cv2.NORM_HAMMING)
    raw_matches = matcher.knnMatch(des1, des2, k=2)

    good = []
    for pair in raw_matches:
        if len(pair) == 2:
            m, n = pair
            if m.distance < config.ORB_RATIO_TEST * n.distance:
                good.append(m)

    if len(good) < config.ORB_MIN_GOOD_MATCHES:
        if warn_on_fail:
            print(f"[WARNING] {image_name}: Only {len(good)} good ORB matches "
                  f"(min {config.ORB_MIN_GOOD_MATCHES}); keeping original slots.")
        return slots, {"aligned": False, "good_matches": len(good), "inliers": 0}

    src_pts = np.float32([kp1[m.queryIdx].pt for m in good]).reshape(-1, 1, 2)
    dst_pts = np.float32([kp2[m.trainIdx].pt for m in good]).reshape(-1, 1, 2)

    M, inliers = cv2.estimateAffinePartial2D(
        src_pts, dst_pts, method=cv2.RANSAC, ransacReprojThreshold=5.0
    )

    inlier_count = int(np.sum(inliers)) if inliers is not None else 0
    if M is None or inlier_count < config.ORB_MIN_INLIERS:
        if warn_on_fail:
            print(f"[WARNING] {image_name}: RANSAC found only {inlier_count} inliers "
                  f"(min {config.ORB_MIN_INLIERS}); keeping original slots.")
        return slots, {"aligned": False, "good_matches": len(good), "inliers": inlier_count}

    # Sanity check: scale should stay near 1.0 for a fixed/shifted pole camera
    scale = float(np.hypot(M[0, 0], M[0, 1]))
    if not (0.85 <= scale <= 1.15):
        if warn_on_fail:
            print(f"[WARNING] {image_name}: Unrealistic scale {scale:.2f} from RANSAC; "
                  f"keeping original slots.")
        return slots, {"aligned": False, "good_matches": len(good), "inliers": inlier_count}

    dx, dy = float(M[0, 2]), float(M[1, 2])
    shift_mag = float(np.hypot(dx, dy))

    # If the estimated shift is only a few pixels, keep the original slots to avoid jitter
    if shift_mag < config.ORB_MIN_SHIFT_PX:
        return slots, {
            "aligned": True,
            "kept_original": True,
            "good_matches": len(good),
            "inliers": inlier_count,
            "dx": 0.0,
            "dy": 0.0,
        }

    aligned_slots = []
    for slot in slots:
        pts = np.array(slot["points"], dtype=np.float32).reshape(-1, 1, 2)
        transformed = cv2.transform(pts, M).reshape(-1, 2)
        aligned_slots.append({
            "id": slot["id"],
            "points": np.round(transformed).astype(int).tolist(),
        })

    return aligned_slots, {
        "aligned": True,
        "kept_original": False,
        "good_matches": len(good),
        "inliers": inlier_count,
        "dx": dx,
        "dy": dy,
    }


def save_slots_preview(image_path, slots, output_path=config.OUTPUT_DIR / "slots_preview.jpg"):
    """Draw all slot polygons and their IDs on an image and save it."""
    img = cv2.imread(str(image_path))
    if img is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")

    preview = img.copy()
    for slot in slots:
        pts = np.array(slot["points"], dtype=np.int32)
        cv2.polylines(preview, [pts], isClosed=True, color=(0, 255, 255), thickness=2)

        # Place slot ID at the polygon centroid
        cx = int(np.mean(pts[:, 0]))
        cy = int(np.mean(pts[:, 1]))
        cv2.putText(
            preview,
            str(slot["id"]),
            (cx - 10, cy + 5),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0, 255, 255),
            2,
            cv2.LINE_AA,
        )

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(output_path), preview)
    print(f"Saved slots preview to {output_path}")


def manual_click_slots(image_path, output_json=config.SLOTS_FILE):
    """Interactive OpenCV tool to manually define 4-point parking slots.

    Controls:
      - Left click: add a corner point (every 4 clicks creates a new slot)
      - 'u': undo last point (or last slot if no points are pending)
      - 's': save slots to JSON and exit
      - 'q': quit without saving
    """
    base_img = cv2.imread(str(image_path))
    if base_img is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")

    slots = []
    current_points = []
    window_name = "Manual Slot Tool (4 clicks/slot | u=undo | s=save | q=quit)"

    def on_mouse(event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN:
            current_points.append([x, y])
            if len(current_points) == 4:
                slots.append({
                    "id": str(len(slots) + 1),
                    "points": list(current_points),
                })
                current_points.clear()

    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.setMouseCallback(window_name, on_mouse)

    while True:
        display = base_img.copy()
        for slot in slots:
            pts = np.array(slot["points"], dtype=np.int32)
            cv2.polylines(display, [pts], True, (0, 255, 0), 2)
            cx, cy = int(np.mean(pts[:, 0])), int(np.mean(pts[:, 1]))
            cv2.putText(display, slot["id"], (cx - 8, cy + 5),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 0), 2)

        for pt in current_points:
            cv2.circle(display, tuple(pt), 4, (0, 0, 255), -1)

        cv2.imshow(window_name, display)
        key = cv2.waitKey(20) & 0xFF

        if key == ord("u"):
            if current_points:
                current_points.pop()
            elif slots:
                slots.pop()
        elif key == ord("s"):
            output_json = Path(output_json)
            output_json.parent.mkdir(parents=True, exist_ok=True)
            with open(output_json, "w", encoding="utf-8") as f:
                json.dump({"source_xml": "manual", "slots": slots}, f, indent=2)
            print(f"Manually saved {len(slots)} slots to {output_json}")
            break
        elif key == ord("q"):
            print("Exited manual slot tool without saving.")
            break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    slots, best_xml_path, _ = generate_slots_from_best_xml()
    matching_jpg = best_xml_path.with_suffix(".jpg")
    save_slots_preview(matching_jpg, slots)
