# Day 13: Document Image Enhancement Tool

A beginner-friendly, interactive **Document Image Enhancement Tool** built with **Python**, **OpenCV**, **NumPy**, and **Gradio**. This project automatically detects tilted documents, corrects perspective distortion, reduces noise, adjusts brightness and contrast, and sharpens text for clear, readable document scans.

---

## 1. Project Overview

Photos of paper documents taken with a smartphone often look tilted, dark, noisy, or washed out. This application provides a clean web interface where you can select from **10 built-in local sample documents** (or optionally upload your own), toggle individual OpenCV enhancement steps, and download the final enhanced document along with a side-by-side before/after comparison.

---

## 2. Project Objectives

- Practice core OpenCV geometric transformations (`warpAffine`, `getRotationMatrix2D`, `resize`, `getAffineTransform`, `getPerspectiveTransform`, `warpPerspective`).
- Practice core OpenCV enhancement techniques (`cvtColor`, `GaussianBlur`, `medianBlur`, `bilateralFilter`, `convertScaleAbs`, `filter2D`).
- Build an automatic 4-corner document detector with a safe fallback when corners cannot be detected confidently.
- Design a clean, modular, beginner-friendly Python codebase without unnecessary complexity.
- Build a polished Gradio web UI with built-in sample selection, live controls, and image download.
- Complete the **5-Tilted-Document Challenge** and save real outputs for inspection.

---

## 3. Technologies Used

- **Python 3.10**
- **OpenCV (`opencv-python`)** — Image loading, transformations, filtering, contour detection
- **NumPy** — Array operations, coordinate ordering, sharpening kernels
- **Gradio** — Interactive web user interface
- **Pillow & Matplotlib** — Sample test image generation and visualization support

---

## 4. Installation Instructions

1. Clone or navigate to the `Day-13` folder inside the internship repository:
   ```bash
   cd Day-13
   ```
2. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```

---

## 5. How to Run the Application

Run the Gradio application directly with:

```bash
python app.py
```

Then open the local URL printed in your terminal (for example `http://127.0.0.1:7860`) in your web browser.

---

## 6. Project Folder Structure

```text
Day-13/
│
├── app.py                          # Main Gradio web application
├── requirements.txt                # Required Python packages
├── README.md                       # Project documentation
│
├── transformations/                # Geometric image transformations
│   ├── __init__.py
│   ├── translation.py              # Shift image horizontally/vertically (warpAffine)
│   ├── rotation.py                 # Rotate image around center (getRotationMatrix2D)
│   ├── scaling.py                  # Resize image larger or smaller (resize)
│   ├── affine.py                   # 3-point affine transformation (getAffineTransform)
│   └── perspective.py              # 4-point perspective warp (getPerspectiveTransform)
│
├── enhancement/                    # Image quality enhancement modules
│   ├── __init__.py
│   ├── grayscale.py                # BGR to Grayscale conversion (cvtColor)
│   ├── denoising.py                # Gaussian, Median, and Bilateral filters
│   ├── brightness_contrast.py      # Alpha/beta scaling (convertScaleAbs)
│   └── sharpening.py               # 3x3 sharpening kernel (filter2D)
│
├── utils/                          # Helper and pipeline modules
│   ├── __init__.py
│   ├── image_loader.py             # Sample listing, loading, BGR/RGB conversion
│   ├── document_detector.py        # Canny + contour-based 4-corner detection
│   ├── image_processor.py          # End-to-end enhancement pipeline
│   └── comparison.py               # Side-by-side before/after image builder
│
├── input_images/                   # 10 local sample document images
├── outputs/                        # Generated outputs from app/pipeline runs
│   ├── enhanced/
│   ├── perspective_corrected/
│   └── comparisons/
│
└── challenge_results/              # Mandatory 5-tilted-document challenge outputs
    ├── document_01/
    ├── document_02/
    ├── document_03/
    ├── document_04/
    └── document_05/
```

---

## 7. Image Transformations Implemented

- **Translation (`transformations/translation.py`)**: Shifts an image left/right (`shift_x`) and up/down (`shift_y`) using a 2×3 translation matrix and `cv2.warpAffine()`.
- **Rotation (`transformations/rotation.py`)**: Rotates an image around its center by a given angle using `cv2.getRotationMatrix2D()` and `cv2.warpAffine()`.
- **Scaling (`transformations/scaling.py`)**: Resizes an image by a scale factor using `cv2.resize()` (`INTER_AREA` when shrinking, `INTER_CUBIC` when enlarging).
- **Affine Transformation (`transformations/affine.py`)**: Maps 3 source points to 3 destination points using `cv2.getAffineTransform()` and `cv2.warpAffine()`, preserving parallel lines.
- **Perspective Transformation (`transformations/perspective.py`)**: Orders 4 detected corner points (`top-left`, `top-right`, `bottom-right`, `bottom-left`) and warps the tilted quadrilateral into a flat top-down rectangle using `cv2.getPerspectiveTransform()` and `cv2.warpPerspective()`.

---

## 8. Image Enhancement Techniques Implemented

- **Grayscale Conversion (`enhancement/grayscale.py`)**: Uses `cv2.cvtColor(..., cv2.COLOR_BGR2GRAY)` to remove color distractions and focus on text luminance.
- **Gaussian Blur (`enhancement/denoising.py`)**: Uses `cv2.GaussianBlur()` to gently smooth general camera noise.
- **Median Blur (`enhancement/denoising.py`)**: Uses `cv2.medianBlur()` to remove salt-and-pepper specks without overly smearing edges.
- **Bilateral Filter (`enhancement/denoising.py`)**: Uses `cv2.bilateralFilter()` to smooth flat paper areas while keeping text edges sharp (used as the default denoiser).
- **Brightness & Contrast (`enhancement/brightness_contrast.py`)**: Uses `cv2.convertScaleAbs(image, alpha=contrast, beta=brightness)` to brighten dark scans and increase contrast between ink and paper.
- **Image Sharpening (`enhancement/sharpening.py`)**: Applies a 3×3 sharpening kernel with `cv2.filter2D()` to make text edges crisper after denoising.

---

## 9. Processing Pipeline

Each image passes through `process_document()` in `utils/image_processor.py` in this order:

1. **Load Original**: Keep a copy of the original BGR image untouched.
2. **Perspective Correction (Optional)**: Detect the 4 outer document corners using `detect_document_corners()`. If 4 confident corners are found, warp the document flat; otherwise safely keep the original framing.
3. **Grayscale Conversion (Optional)**: Convert to single-channel grayscale.
4. **Noise Reduction**: Apply `None`, `Gaussian`, `Median`, or `Bilateral` filtering.
5. **Brightness & Contrast**: Apply `alpha` (contrast) and `beta` (brightness) adjustments.
6. **Sharpening (Optional)**: Apply the 3×3 sharpening filter.
7. **Output & Comparison**: Generate the final enhanced image and a side-by-side before/after comparison image.

---

## 10. Sample Image Dataset

All **10 sample images** in `input_images/` are **locally generated realistic test documents** created with Python (`Pillow` and `OpenCV`) so the application works 100% offline with zero external URL dependencies or copyright issues.

| # | Filename | Document Type | Condition |
|---|----------|---------------|-----------|
| 1 | `01_tilted_invoice.jpg` | Business Invoice | Tilted on dark wood desk |
| 2 | `02_tilted_receipt.jpg` | Retail Grocery Receipt | Tilted on slate surface |
| 3 | `03_tilted_application_form.jpg` | Registration Form | Tilted on warm table |
| 4 | `04_tilted_certificate.jpg` | Achievement Certificate | Tilted on dark wood desk |
| 5 | `05_tilted_business_letter.jpg` | Formal Letter | Tilted on slate surface |
| 6 | `06_tilted_printed_article.jpg` | Printed Technical Article | Tilted on dark wood desk |
| 7 | `07_shadowed_letter.jpg` | Formal Letter | Strong diagonal shadow |
| 8 | `08_low_light_invoice.jpg` | Business Invoice | Underexposed / low light + noise |
| 9 | `09_noisy_scanned_form.jpg` | Registration Form | Salt-and-pepper scan noise |
| 10 | `10_faded_printed_report.jpg` | Printed Article | Low-contrast / washed-out |

---

## 11. Five-Tilted-Document Challenge Results

Five genuinely tilted documents (`01` through `05`) were processed using the default pipeline (`Perspective=On`, `Grayscale=On`, `Denoise=Bilateral`, `Brightness=+10`, `Contrast=1.15x`, `Sharpening=On`). Each folder under `challenge_results/` contains `original.jpg`, `perspective_corrected.jpg`, `final_enhanced.jpg`, and `comparison.jpg`.

| Challenge Folder | Source Image | Perspective Detected | Original Size | Final Enhanced Size | Comparison |
|------------------|--------------|----------------------|---------------|---------------------|------------|
| `document_01` | `01_tilted_invoice.jpg` | Yes | 1200 × 1500 px | 866 × 1166 px | [comparison.jpg](challenge_results/document_01/comparison.jpg) |
| `document_02` | `02_tilted_receipt.jpg` | Yes | 1200 × 1500 px | 658 × 1156 px | [comparison.jpg](challenge_results/document_02/comparison.jpg) |
| `document_03` | `03_tilted_application_form.jpg` | Yes | 1200 × 1500 px | 905 × 1188 px | [comparison.jpg](challenge_results/document_03/comparison.jpg) |
| `document_04` | `04_tilted_certificate.jpg` | Yes | 1300 × 1300 px | 1035 × 874 px | [comparison.jpg](challenge_results/document_04/comparison.jpg) |
| `document_05` | `05_tilted_business_letter.jpg` | Yes | 1200 × 1500 px | 849 × 1145 px | [comparison.jpg](challenge_results/document_05/comparison.jpg) |

---

## 12. Before-and-After Comparison Preview

![Invoice Before and After](challenge_results/document_01/comparison.jpg)

---

## 13. Biggest Impact on Document Quality

- **Perspective Correction** had the biggest structural impact on tilted documents: removing the background desk and straightening the page into a flat rectangle makes the document immediately look like a real flatbed scan.
- **Contrast + Sharpening** had the biggest readability impact on faded or low-light documents: increasing `alpha` separates dark text from gray paper, while the 3×3 sharpening kernel restores crisp character edges.

---

## 14. Challenges Faced & Solutions

1. **Corner Point Ordering**: `cv2.approxPolyDP()` can return the 4 corners in any order, which causes twisted warps.
   - **Solution**: Implemented `order_points()` in `transformations/perspective.py` using `(x + y)` sums and `(y - x)` differences to consistently order `[top-left, top-right, bottom-right, bottom-left]`.
2. **Inner Rectangular Borders on Flat Documents**: On `09_noisy_scanned_form.jpg`, a large printed rectangular frame inside the flat white page could be mistaken for a document boundary.
   - **Solution**: Used `cv2.RETR_EXTERNAL`, added area-ratio bounds (`0.15` to `0.95` of total image area), and added `is_already_upright_inner_border()` to ignore upright inner borders on flat white pages so `09_noisy_scanned_form.jpg` preserves its full `900 × 1200 px` framing.
3. **Blurring Text During Denoising**: Strong Gaussian blur made small text harder to read.
   - **Solution**: Used **Bilateral Filtering** as the default denoising method, followed by a gentle 3×3 sharpening kernel.

---

## 15. Future Improvements

- Add adaptive thresholding (`cv2.adaptiveThreshold`) as an optional "Black & White Scan" mode for removing heavy shadows.
- Add automatic 90°/180° orientation detection.
- Integrate OCR (e.g., Tesseract) to extract text from the enhanced document.
