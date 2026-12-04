# Document Image Enhancement Tool

A beginner-friendly Python, OpenCV, and Gradio application that straightens tilted documents and improves text clarity and readability.

---

## 1. Project Overview

Photos of paper documents are often tilted, noisy, dark, or slightly blurry. This tool detects the 4 outer corners of a tilted document, applies a perspective transformation to make it flat, and then enhances the image using grayscale conversion, noise reduction, brightness/contrast adjustment, and sharpening.

---

## 2. Project Objectives

- Practice basic OpenCV perspective correction (`cv2.findContours`, `cv2.getPerspectiveTransform`, `cv2.warpPerspective`).
- Practice basic OpenCV enhancement techniques (`cv2.cvtColor`, `cv2.bilateralFilter`, `cv2.convertScaleAbs`, `cv2.filter2D`).
- Build a clean, default Gradio web interface with single-image and batch processing.
- Complete the 5-tilted-document batch challenge by saving 3 outputs per document (15 files total).

---

## 3. Technologies Used

- **Python**
- **OpenCV (`opencv-python`)**
- **NumPy (`numpy`)**
- **Gradio (`gradio`)**

---

## 4. Perspective Correction

In `correct_perspective()` inside `app.py`:

1. Convert the image to grayscale and apply `cv2.GaussianBlur()` to reduce noise.
2. Detect edges with `cv2.Canny()` and dilate slightly to close small border gaps.
3. Find outer contours using `cv2.findContours()`.
4. Look for a convex 4-point contour covering between 15% and 95% of the image area.
5. Order the 4 corner points (`top-left`, `top-right`, `bottom-right`, `bottom-left`) using `order_points()`.
6. Warp the tilted document into a flat rectangle with `cv2.getPerspectiveTransform()` and `cv2.warpPerspective()`.
7. If no 4-corner document boundary is found, safely fall back to the original image and display a status message.

---

## 5. Image Enhancement Steps

In `enhance_document()` inside `app.py`:

1. **Grayscale Conversion**: `cv2.cvtColor(corrected, cv2.COLOR_BGR2GRAY)` removes color distractions.
2. **Noise Reduction**: `cv2.bilateralFilter(gray, 7, 50, 50)` smooths paper grain while keeping text edges sharp.
3. **Brightness & Contrast**: `cv2.convertScaleAbs(denoised, alpha=1.2, beta=12)` improves text contrast and paper brightness.
4. **Sharpening**: `cv2.filter2D()` with a basic 3×3 kernel (`[[0, -1, 0], [-1, 5, -1], [0, -1, 0]]`) makes text edges crisper.

---

## 6. Dataset Description

The `dataset/` folder contains **10 sample document images** (`document1.jpg` to `document10.jpg`) generated locally with `create_dataset.py` using OpenCV and NumPy so the project runs 100% offline:

- `document1.jpg` – `document5.jpg`: Five clearly tilted documents on desk backgrounds (for the mandatory challenge)
- `document6.jpg`: Tilted document with a diagonal shadow
- `document7.jpg`: Straight scanned memo
- `document8.jpg`: Mobile phone photo with slight tilt and uneven lighting
- `document9.jpg`: Slightly blurred lab sheet
- `document10.jpg`: Low-light / dark flat document

---

## 7. Installation Instructions

```bash
cd Document-Image-Enhancement
pip install -r requirements.txt
```

(Optional) Regenerate the sample dataset anytime with:
```bash
python create_dataset.py
```

---

## 8. How to Run the Gradio Application

```bash
python app.py
```

Open the local URL printed in your terminal (for example, `http://127.0.0.1:7860`) in your browser.

---

## 9. Main Project Features

- **Single Image Enhancement**: Upload a document image or click any of the 10 sample images in **Examples**, then click **Process Image** to see Original, Perspective Corrected, and Final Enhanced results.
- **Batch Processing**: Upload multiple tilted documents or click **Process 5 Tilted Sample Images** to process all 5 tilted documents together and view them in a comparison gallery.

---

## 10. Mandatory Challenge Explanation

The batch processing tab processes **5 tilted documents** (`document1.jpg` to `document5.jpg`) through the same pipeline and saves **3 outputs per image** (15 files total):

1. `original.png`
2. `perspective_corrected.png`
3. `enhanced.png`

---

## 11. Output Folder Structure

```text
Document-Image-Enhancement/
│
├── app.py
├── create_dataset.py
├── requirements.txt
├── README.md
│
├── dataset/
│   ├── document1.jpg
│   ├── ...
│   └── document10.jpg
│
└── outputs/
    ├── image_1/
    │   ├── original.png
    │   ├── perspective_corrected.png
    │   └── enhanced.png
    ├── image_2/
    │   └── ...
    └── image_5/
        └── ...
```
