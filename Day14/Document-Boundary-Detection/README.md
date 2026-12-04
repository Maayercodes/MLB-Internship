# Document Boundary Detection Tool

A beginner-friendly Python, OpenCV, and Gradio mini-project that detects the outer boundaries of documents in images and supports batch processing for multiple documents.

---

## 1. Project Overview

When photographing or scanning a document, the first step in many Computer Vision pipelines is finding where the document is located inside the image. This tool uses basic OpenCV image-processing steps to detect the largest outer document contour and draw it on the original image.

---

## 2. Objectives

- Learn how to build a complete, working Computer Vision pipeline using basic OpenCV functions.
- Understand grayscale conversion, Gaussian blur, Canny edge detection, morphological operations, and contour detection.
- Build a clean Gradio web interface using Gradio's default components.
- Complete the mandatory batch-processing challenge by saving 4 outputs for each of 10 document images (40 output files total).

---

## 3. Technologies Used

- **Python**
- **OpenCV (`opencv-python`)**
- **NumPy (`numpy`)**
- **Gradio (`gradio`)**

---

## 4. How Document Detection Works

Each image is processed in `detect_document_boundary()` inside `app.py` using these steps:

1. **Load Image**: Read the image with `cv2.imread()` (or convert uploaded RGB images to BGR with `cv2.cvtColor()`).
2. **Grayscale Conversion**: Convert the color image to grayscale using `cv2.cvtColor(..., cv2.COLOR_BGR2GRAY)`.
3. **Gaussian Blur**: Smooth out small noise using `cv2.GaussianBlur()`.
4. **Canny Edge Detection**: Find edges in the image using `cv2.Canny()`.
5. **Morphological Closing**: Clean small noise and connect broken edge gaps using `cv2.morphologyEx(..., cv2.MORPH_CLOSE, kernel)`.
6. **Contour Detection**: Find outer contours using `cv2.findContours(..., cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)`.
7. **Largest Contour**: Select the largest contour by `cv2.contourArea()` (checking that it covers at least 5% of the image area, or showing a clear message if no suitable boundary is found).
8. **Draw Boundary**: Draw the detected boundary onto a copy of the original image using `cv2.drawContours()`.

---

## 5. Dataset Description

The `dataset/` folder contains **12 locally generated test document images** (`document1.jpg` to `document12.jpg`) created with Python so the project works completely offline without broken URLs. The images cover:

- **Straight scanned documents** (`document1.jpg`, `document8.jpg`)
- **Mobile phone photos on desks** (`document2.jpg`)
- **Tilted documents** (`document3.jpg`, `document4.jpg`, `document7.jpg`, `document11.jpg`)
- **Shadows / uneven lighting** (`document5.jpg`, `document9.jpg`, `document12.jpg`)
- **Slightly blurred documents** (`document6.jpg`, `document10.jpg`)

---

## 6. How to Install Dependencies

```bash
cd Document-Boundary-Detection
pip install -r requirements.txt
```

---

## 7. How to Run the Gradio Application

```bash
python app.py
```

Open the local URL shown in your terminal (for example, `http://127.0.0.1:7860`) in your browser.

---

## 8. Main Project Features

- **Single Image Detection**: Upload your own document image or click any of the 12 sample images under **Examples**, then click **Process Image**.
- **Safe Handling**: Shows a clear message instead of crashing if no image is provided or no suitable contour is found.
- **Batch Processing**: Upload multiple images or click **Process 10 Sample Dataset Images** to process 10 documents at once and preview all detected boundaries in a gallery.

---

## 9. Mandatory Challenge Task — Batch Processing

The batch processing feature processes **10 different document images** (`document1.jpg` through `document10.jpg`) and saves **4 output images per document** (40 files total):

1. `original.png` — Original input image
2. `edges.png` — Canny edge detection result
3. `morphological.png` — Morphological closing result
4. `final_boundary.png` — Original image with the detected boundary drawn in green

---

## 10. Output Folder Structure

```text
Document-Boundary-Detection/
│
├── app.py
├── requirements.txt
├── README.md
│
├── dataset/
│   ├── document1.jpg
│   ├── ...
│   └── document12.jpg
│
└── outputs/
    ├── image_1/
    │   ├── original.png
    │   ├── edges.png
    │   ├── morphological.png
    │   └── final_boundary.png
    ├── image_2/
    │   └── ...
    └── image_10/
        └── ...
```
