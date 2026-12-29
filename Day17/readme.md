# Day 17 – Optical Character Recognition (OCR)

## Overview

Day 17 focuses on learning and implementing Optical Character Recognition (OCR) using Python and EasyOCR.

OCR is a computer vision technology that extracts readable text from images and documents. It is commonly used in document processing, invoices, receipts, books, ID cards, signboards, and number plate recognition.

This project covers OCR fundamentals, different OCR libraries, image preprocessing, text extraction, and a Gradio-based OCR Document Reader application.

## Learning Objectives

- Understand what OCR is and how it works.
- Learn real-world applications and challenges of OCR.
- Understand the importance of image preprocessing.
- Explore Tesseract OCR, EasyOCR, and PaddleOCR.
- Learn about multi-threading and parallel processing support in OCR libraries.
- Perform text extraction using EasyOCR.
- Compare OCR results on different images.
- Improve OCR results using OpenCV preprocessing techniques.
- Build a simple OCR application using Gradio.

## 1. Introduction to OCR

**Optical Character Recognition (OCR)** converts text present in images into machine-readable digital text.

### How OCR Works

A typical OCR workflow consists of the following steps:

1. Image Input – Provide an image containing text.
2. Image Preprocessing – Improve image quality using grayscale conversion, denoising, thresholding, and enhancement.
3. Text Detection – Locate text regions inside the image.
4. Text Recognition – Identify characters and words.
5. Text Extraction – Return recognized text as digital output.

### Applications of OCR

- Invoice and receipt processing.
- Document digitization.
- Number plate recognition.
- ID card and passport reading.
- Book and newspaper digitization.
- Signboard and street text recognition.
- Automated form processing.

### Challenges in OCR

- Blurry images.
- Poor lighting conditions.
- Handwritten text recognition.
- Rotated or tilted documents.
- Background noise.
- Small text sizes.
- Different fonts and text styles.

### Importance of Image Preprocessing

Image preprocessing improves the quality of input images and can help OCR models recognize text more accurately.

Techniques studied:

- Grayscale Conversion
- Contrast Enhancement
- CLAHE
- Gaussian Blur
- Image Sharpening

## 2. OCR Libraries

Three popular OCR libraries were explored.

| Library | Advantages | Limitations |
|---|---|---|
| Tesseract OCR | Free, open-source, lightweight, supports many languages | Sensitive to image quality and complex layouts |
| EasyOCR | Simple Python API, supports multiple languages, detects text locations | Model downloads and relatively higher resource usage |
| PaddleOCR | Advanced text detection and recognition, useful for document processing | More complex installation and configuration |

### When to Use Each Library

**Tesseract OCR**
- Printed documents.
- Scanned text.
- Lightweight OCR applications.

**EasyOCR**
- General image text extraction.
- Signboards and photographs.
- Beginner-friendly Python OCR applications.

**PaddleOCR**
- Complex document processing.
- Advanced OCR pipelines.
- Applications requiring scalable inference.

### Multi-Threading Support

Multi-threading and parallel processing can improve OCR performance when processing large numbers of images.

| OCR Library | Multi-threading / Parallel Processing |
|---|---|
| Tesseract OCR | Supports CPU multi-threading through OpenMP. It can use multiple CPU threads for processing a page. |
| EasyOCR | Uses PyTorch and can be integrated into parallel processing workflows. Concurrent execution should be configured and benchmarked carefully. |
| PaddleOCR | Supports multi-process inference and parallel inference on supported devices and pipelines. |

**Conclusion:** All three libraries can be used in parallel-processing workflows, but their implementation differs. Tesseract has documented OpenMP support, while PaddleOCR provides explicit multi-process and multi-device inference features. EasyOCR can be integrated into custom parallel workflows using its underlying PyTorch framework.

## 3. Coding Practice – EasyOCR

EasyOCR was selected as the primary OCR library for practical implementation.

### Installation

```bash
pip install easyocr
pip install opencv-python matplotlib numpy
```

### OCR Reader Initialization

```python
import easyocr

reader = easyocr.Reader(['en'], gpu=False)
```

### Coding Tasks Completed in the Notebook

The `ocr_practice.ipynb` notebook contains the following exercises:

1. Importing required libraries.
2. Setting up image and output directories.
3. Initializing the EasyOCR reader.
4. Loading and displaying an image.
5. Extracting text from an image.
6. Combining recognized text into a single string.
7. Displaying detected text locations using bounding boxes.
8. Converting images into grayscale.
9. Performing OCR on grayscale images.
10. Applying CLAHE and image sharpening.
11. Performing OCR on enhanced images.
12. Comparing OCR confidence scores.
13. Visualizing confidence scores using Matplotlib.
14. Saving extracted text into TXT files.
15. Creating a reusable OCR processing function.
16. Loading multiple images.
17. Processing all available images.
18. Comparing OCR confidence across images.
19. Saving extracted text for all images.
20. Generating a CSV comparison report.

### Image Testing

The practice dataset includes different types of text-containing images:

- Printed documents.
- Receipts and invoices.
- Signboards.
- Book pages.
- Handwritten notes (if available).
- Forms and other printed materials.

At least 15 images are included in the dataset to test OCR under different lighting conditions, text sizes, and image qualities.

### OCR Preprocessing Comparison

Three different image conditions are compared:

| Image Type | Technique |
|---|---|
| Original | Direct OCR extraction |
| Grayscale | RGB/BGR to grayscale conversion |
| Enhanced | CLAHE and sharpening |

OCR confidence scores are compared to observe how preprocessing affects text recognition.

**Note:** Higher confidence does not always mean that the recognized text is completely correct. Extracted text should also be checked against the original image.

## 4. Mini Project – Simple OCR Document Reader

### Project Description

A Python-based OCR application was developed using EasyOCR, OpenCV-compatible image input, and Gradio.

The application allows users to upload document images, extract visible text, view the original image, and download extracted text as a `.txt` file.

### Features

- Upload images containing text.
- Extract text using EasyOCR.
- Display the original uploaded image.
- Display recognized text in a textbox.
- Save extracted text automatically.
- Download extracted text as a TXT file.
- Simple and user-friendly Gradio interface.

### Technologies Used

- Python
- EasyOCR
- Gradio
- PyTorch
- OpenCV (used in OCR practice)
- NumPy
- Matplotlib

### How to Run

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
python app.py
```

Open the local Gradio URL in your browser.

To generate a temporary public Gradio link, use:

```python
app.launch(share=True)
```

## 5. Project Structure

```text
Day-17/
│
├── OCR_Practice/
│   │
│   ├── images/
│   │   └── Sample OCR Images
│   │
│   ├── extracted_text/
│   │   ├── Individual TXT Files
│   │   └── ocr_comparison.csv
│   │
│   └── ocr_practice.ipynb
│
├── Mini_Project/
│   │
│   ├── app.py
│   ├── requirements.txt
│   │
│   └── extracted_text/
│
└── README.md
```

## 6. Results and Observations

The OCR experiments compare text recognition on original, grayscale, and enhanced images.

The comparison report contains confidence scores for each image and preprocessing method.

Important observations:

- Image quality affects OCR recognition.
- Clear printed text is generally easier to recognize.
- Handwritten text can be more challenging.
- Grayscale conversion can simplify image processing.
- CLAHE can improve local contrast.
- Sharpening can help make text edges clearer.
- Preprocessing does not guarantee better OCR results for every image.

## 7. Challenges Faced

- Recognizing text from different image qualities.
- Handling blurry and low-light images.
- Extracting handwritten text.
- Comparing OCR output before and after preprocessing.
- Understanding confidence scores.
- Managing multiple image inputs and saving extracted text files.

## 8. Future Improvements

- Support additional languages.
- Add PDF document support.
- Implement batch document processing.
- Add OCR bounding-box visualization in the Gradio application.
- Improve document preprocessing.
- Add searchable document storage.
- Implement more advanced document information extraction.



## 9. Conclusion

Day 17 introduced Optical Character Recognition and its practical applications in Computer Vision.

Different OCR libraries were explored, and EasyOCR was implemented to extract text from multiple images. OpenCV preprocessing techniques were applied to compare OCR performance under different image conditions.

Finally, a Simple OCR Document Reader was developed using Python, EasyOCR, and Gradio to provide an interactive interface for extracting and downloading text from images.

---

**Technologies:** Python | EasyOCR | OpenCV | PyTorch | NumPy | Matplotlib | Gradio