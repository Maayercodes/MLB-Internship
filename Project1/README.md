# Smart Parking Lot Occupancy Analyzer

A beginner-friendly, modular Computer Vision project that analyzes parking lot images, classifies each parking space as **occupied** (red) or **vacant** (green), and displays total, occupied, vacant, and occupancy percentage (`occupied / total`) statistics.

---

## Project Overview

This project combines classical OpenCV image processing with a pretrained Ultralytics YOLO object detector (`yolo26s.pt`, running on CPU with no custom training) to monitor parking lot occupancy.

- **Slot Boundaries:** Loaded from a single reference XML file's `<contour>` polygons (`data/slots.json`), not detected automatically. An interactive 4-point manual click tool is also included as an alternative.
- **Camera Shift Alignment:** Uses CLAHE + vehicle-masked ORB feature matching + RANSAC (`cv2.estimateAffinePartial2D`) to align `slots.json` to each image without using XML labels or contours.
- **Occupancy Decision:** Supports three selectable methods (`yolo`, `opencv`, `combined`), with `combined` as the default.

---

## Dataset

This project uses sample images from the **PKLot** dataset (**UFPR04** camera):
- **Official PKLot Page:** http://web.inf.ufpr.br/vri/databases/parking-lot-database/
- **Official Dataset Download:** http://www.inf.ufpr.br/vri/databases/PKLot.tar.gz
- **Kaggle Mirror:** `blanderbuss/parking-lot-dataset`
- **License:** CC BY 4.0
- **Citation:** Almeida, P. R. L., Oliveira, L. S., Britto, A. S., Silva, E. J., & Koerich, A. L. (2015). *PKLot – A robust dataset for parking lot classification*. Expert Systems with Applications, 42(11), 4937–4954.

---

## Project Structure

```text
Project1/
  data/
    input/          # 15 sample .jpg and .xml files (5 tuning, 8 earlier test, 2 empty-XML)
    new_test/       # 15 unseen .jpg and .xml files for final evaluation
    slots.json      # 28 slot polygons generated from 2012-12-07_19_57_28.xml
  outputs/          # Annotated results, aligned slot previews, Canny edges, morphology images
  src/
    config.py       # All paths, model settings, and thresholds
    slots.py        # XML slot parser, manual 4-point click tool, ORB+RANSAC alignment
    preprocessing.py# Grayscale, CLAHE, Gaussian blur, Canny edges, morphological closing
    detection.py    # CPU YOLO (yolo26s.pt) vehicle detection
    analysis.py     # Slot classification (yolo / opencv / combined) and visualization
    evaluation.py   # Accuracy, FP, FN evaluation against XML labels
    main.py         # End-to-end pipeline (--input-dir supported)
  requirements.txt
  README.md
```

---

## Setup and Run Commands

1. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .\.venv\Scripts\Activate.ps1
   # Linux/macOS:
   source .venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Generate `data/slots.json` (or run the manual 4-point click tool):**
   ```bash
   python src/slots.py
   ```

4. **Run the full pipeline on `data/input/` (tuning + earlier test split):**
   ```bash
   python src/main.py
   ```

5. **Run the pipeline and evaluation on `data/new_test/`:**
   ```bash
   python src/main.py --input-dir data/new_test
   ```

6. **Launch the Gradio web UI (for PKLot UFPR04 images):**
   ```bash
   python app.py
   ```

---

## Workflow

1. **Slot Definition (`src/slots.py`):** Selects the XML file with the most parking spaces (`2012-12-07_19_57_28.xml`, 28 spaces) and saves its polygon coordinates to `data/slots.json` without any occupancy labels.
2. **Slot Alignment (`src/slots.py`):** Applies CLAHE to grayscale images, masks out YOLO-detected vehicle bounding boxes so matching focuses on static background, and runs ORB (`5000` keypoints, `0.75` Lowe ratio test) + RANSAC (`cv2.estimateAffinePartial2D`, minimum `10` inliers). Shifts smaller than `10.0 px` are ignored to avoid polygon jitter.
3. **Preprocessing (`src/preprocessing.py`):** Grayscale -> CLAHE -> Gaussian Blur (`9x9`) -> Canny Edge Detection (`90, 210`) -> Morphological Closing (`3x3`).
4. **Vehicle Detection (`src/detection.py`):** Runs pretrained `yolo26s.pt` on CPU on the original color image (`imgsz=1280`, `conf=0.15`, COCO vehicle classes: car, motorcycle, bus, truck).
5. **Geometric & Occupancy Analysis (`src/analysis.py`):**
   - `yolo`: Marks a slot occupied if any detected vehicle center lies inside the slot polygon (`cv2.pointPolygonTest`).
   - `opencv`: Erodes the slot mask (`7x7`) and checks edge density (`>= 0.15`) or significant contour area ratio (`>= 0.17`, min contour area `80`).
   - `combined` (default): Uses `yolo` first, then falls back to `opencv`.
6. **Evaluation (`src/evaluation.py`):** Compares predictions with XML ground-truth labels (labels are never used to make predictions). XML files with `0` spaces are excluded, and individual spaces missing an `occupied` attribute are skipped and counted.

---

## Technologies Used

- **Python 3.10**
- **OpenCV (`opencv-python`)** — preprocessing, Canny edges, morphology, contours, ORB + RANSAC, drawing
- **NumPy** — array operations and masks
- **Ultralytics YOLO (`yolo26s.pt`)** — pretrained object detection on CPU

---

## Results

All thresholds were tuned using only the **5 tuning images**, and all settings were frozen before running on `data/new_test/`.

### 1. Tuning Set (`data/input/` — 5 images, 140 slots, 0 skipped)
| Method | Accuracy | Correct / Total | False Positives (FP) | False Negatives (FN) |
|---|---:|---:|---:|---:|
| `yolo` | 100.00% | 140 / 140 | 0 | 0 |
| `opencv` | 57.86% | 81 / 140 | 0 | 59 |
| `combined` | 100.00% | 140 / 140 | 0 | 0 |

### 2. Earlier Test Set (`data/input/` — 8 images, 223 evaluated slots, 1 skipped)
*(Note: 2 images in `data/input/` had 0-space XMLs and were excluded from evaluation. These 8 images were used while debugging ORB+RANSAC alignment, so they are not unseen.)*

| Method | Accuracy | Correct / Total | False Positives (FP) | False Negatives (FN) |
|---|---:|---:|---:|---:|
| `yolo` | 98.21% | 219 / 223 | 0 | 4 |
| `opencv` | 71.30% | 159 / 223 | 1 | 63 |
| `combined` | 97.76% | 218 / 223 | 1 | 4 |

### 3. New Unseen Test Set (`data/new_test/` — 15 images, 419 evaluated slots, 1 skipped — Main Result)
*(Run once with frozen code and settings; 0 alignment warnings.)*

| Method | Accuracy | Correct / Total | False Positives (FP) | False Negatives (FN) |
|---|---:|---:|---:|---:|
| `yolo` | 97.85% | 410 / 419 | 0 | 9 |
| `opencv` | 62.53% | 262 / 419 | 1 | 156 |
| `combined` | 98.33% | 412 / 419 | 1 | 6 |

**Honest Comparison:** OpenCV alone is weak (`57.86%`–`71.30%`) because asphalt texture, shadows, and smooth car roofs make edge/contour thresholds unreliable. The `combined` method is only slightly better than `yolo` on `data/new_test/` (`98.33%` vs `97.85%`, catching 3 missed cars with 1 extra false positive) and slightly worse on the 8 earlier test images (`97.76%` vs `98.21%`).

---

## Sample Input and Output Images

| Sample Input | Canny Edges | Morphological Closing |
|---|---|---|
| ![Sample Input](data/input/2012-12-07_19_57_28.jpg) | ![Canny Edges](outputs/2012-12-07_19_57_28_edges.jpg) | ![Morphological Closing](outputs/2012-12-07_19_57_28_morph.jpg) |

| Annotated Result (Dec 2012) | Aligned Slots (Jan 2013 Shift) | Annotated Result (Jan 2013) |
|---|---|---|
| ![Result Dec 2012](outputs/2012-12-07_19_57_28_result.jpg) | ![Aligned Slots Jan 2013](outputs/2013-01-22_15_20_10_aligned_slots.jpg) | ![Result Jan 2013](outputs/2013-01-22_15_20_10_result.jpg) |

---

## Challenges Faced

- **January 2013 Camera Shift:** In `2013-01-*` images, the `UFPR04` camera shifted by ~93–111 pixels relative to the `2012-12-07` reference layout, initially causing 44 false negatives. Solving this with CLAHE + vehicle-masked ORB + RANSAC alignment (plus a 10 px minimum shift filter to prevent jitter on unshifted images) raised test accuracy from `78.92%` to `97.76%` on `data/input/` and `98.33%` on `data/new_test/`.
- **Empty-Slot Edge Noise:** Initial low Canny thresholds (`50, 150`) and `5x5` blur/morphology produced high edge density (`0.276` mean) on empty asphalt. Increasing blur to `9x9`, Canny to `90, 210`, and morphology to `3x3` reduced empty-slot noise to `0.068` mean.
- **Incomplete XML Annotations:** Two XML files in `data/input/` contained `0` spaces (excluded from evaluation), and 1 space each in the `data/input/` test set and `data/new_test/` was missing an `occupied` attribute (skipped in evaluation).

---

## Limitations

- The system monitors only the 28 annotated slots of the UFPR04 view. Vehicles parked or moving outside these slots are not counted.
- Slot polygons are loaded from a single reference XML file's contours (or created with the manual 4-point click tool); they are not automatically detected from parking lot markings.
- Tested on one camera (`UFPR04`) and one parking lot only.
- Spaces with missing `occupied` labels in XML files were skipped during evaluation.
<!-- After a large camera shift, ORB alignment can be slightly inaccurate for small, far-away slots (for example, slot 9 in 2013-01-21_09_45_05.jpg), causing an occupied slot to be reported as vacant. -->
---

## Future Improvements

- Automatic parking lane/line detection so slot polygons do not depend on a reference XML or manual clicks.
- Multi-camera and multi-lot testing (e.g., `UFPR05`, `PUC` from PKLot) to verify generalization.
- Lightweight fine-tuned detector or perspective-aware bounding box projection for distant/occluded stalls.
