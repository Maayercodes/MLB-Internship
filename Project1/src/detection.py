"""
Vehicle detection module using Ultralytics pretrained YOLO on CPU.

Runs on the original color image with:
  - model: yolo26s.pt (no training)
  - device: cpu
  - imgsz: 1280
  - low confidence threshold
  - vehicle classes only (car, motorcycle, bus, truck)
"""

from pathlib import Path

import cv2
import numpy as np
from ultralytics import YOLO

import config


def load_model(model_path=config.YOLO_MODEL_PATH):
    """Load the pretrained YOLO model."""
    return YOLO(model_path)


def detect_vehicles(model, image):
    """Run YOLO vehicle detection on the original BGR image.

    Returns a list of dicts, each containing:
      - "bbox": (x1, y1, x2, y2) integer tuple
      - "center": (cx, cy) integer tuple
      - "confidence": float
      - "class_id": int
      - "class_name": str
    """
    results = model.predict(
        source=image,
        imgsz=config.YOLO_IMAGE_SIZE,
        conf=config.YOLO_CONFIDENCE,
        classes=config.VEHICLE_CLASS_IDS,
        device=config.YOLO_DEVICE,
        verbose=False,
    )

    detections = []
    if not results:
        return detections

    result = results[0]
    names = result.names

    for box in result.boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2
        conf = float(box.conf[0])
        cls_id = int(box.cls[0])
        cls_name = names.get(cls_id, str(cls_id))

        detections.append({
            "bbox": (x1, y1, x2, y2),
            "center": (cx, cy),
            "confidence": conf,
            "class_id": cls_id,
            "class_name": cls_name,
        })

    return detections


def save_detection_preview(image, detections, slots, output_path=config.OUTPUT_DIR / "detection_preview.jpg"):
    """Draw slot polygons, YOLO bounding boxes, and box centers and save to outputs/."""
    preview = image.copy()

    # Draw parking slot polygons in yellow
    for slot in slots:
        pts = np.array(slot["points"], dtype=np.int32)
        cv2.polylines(preview, [pts], isClosed=True, color=(0, 255, 255), thickness=2)

    # Draw YOLO bounding boxes and centers
    for det in detections:
        x1, y1, x2, y2 = det["bbox"]
        cx, cy = det["center"]
        label = f"{det['class_name']} {det['confidence']:.2f}"

        cv2.rectangle(preview, (x1, y1), (x2, y2), config.COLOR_VEHICLE, 2)
        cv2.circle(preview, (cx, cy), 4, (0, 0, 255), -1)
        cv2.putText(
            preview,
            label,
            (x1, max(15, y1 - 5)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.45,
            config.COLOR_VEHICLE,
            1,
            cv2.LINE_AA,
        )

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(output_path), preview)
    return output_path


if __name__ == "__main__":
    from slots import load_slots

    sample_images = sorted(config.INPUT_DIR.glob("*.jpg"))
    if not sample_images:
        raise FileNotFoundError(f"No .jpg images found in {config.INPUT_DIR}")

    sample_path = sample_images[0]
    img = cv2.imread(str(sample_path))
    if img is None:
        raise FileNotFoundError(f"Could not read {sample_path}")

    slots = load_slots()
    model = load_model()
    detections = detect_vehicles(model, img)
    out_path = save_detection_preview(img, detections, slots)

    print(f"Image: {sample_path.name}")
    print(f"Detected vehicles: {len(detections)}")
    print(f"Saved detection preview to {out_path}")
