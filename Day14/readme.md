# Day 14 – Edge Detection, Morphological Operations & Document Boundary Detection

## Overview

On Day 14 of my AI/ML internship, I learned about Edge Detection and Morphological Operations using OpenCV. I practiced different edge detection techniques and morphological transformations to understand how images can be processed and analyzed.

I also developed a **Document Boundary Detection Tool** using Python, OpenCV, and Gradio. This application detects document boundaries in images and displays the final result.

## 1. Tasks Completed

### Edge Detection

I learned and practiced the following edge detection techniques:

- **Sobel X:** Detects vertical edges by calculating changes in pixel intensity along the horizontal direction.
- **Sobel Y:** Detects horizontal edges by calculating changes in pixel intensity along the vertical direction.
- **Combined Sobel:** Combines Sobel X and Sobel Y to detect edges in both directions.
- **Laplacian:** Detects edges by calculating the second derivative of image intensity. It highlights rapid intensity changes in different directions.
- **Canny Edge Detection:** Detects edges through noise reduction, gradient calculation, non-maximum suppression, and thresholding.

### Difference Between Sobel, Laplacian, and Canny

| Technique | Purpose |
|---|---|
| Sobel | Detects edges in specific directions (X and Y). |
| Laplacian | Detects edges in multiple directions using the second derivative. |
| Canny | Produces clearer and thinner edges using multiple processing steps and thresholding. |

### Morphological Operations

I practiced the following morphological operations using OpenCV:

- **Erosion:** Shrinks foreground objects and removes small white noise.
- **Dilation:** Expands foreground objects and helps connect broken regions.
- **Opening:** Removes small noise from the foreground using erosion followed by dilation.
- **Closing:** Fills small gaps and holes and connects broken foreground regions.
- **Morphological Gradient:** Highlights object boundaries by calculating the difference between dilation and erosion.
- **Top Hat:** Extracts small bright details from the image.
- **Black Hat:** Extracts small dark details from the image.

## 2. Mini Project – Document Boundary Detection Tool

I developed a Document Boundary Detection Tool using Python, OpenCV, and Gradio.

The main purpose of this project is to detect the outer boundary of a document from an uploaded image and highlight it on the original image.

### Processing Workflow

1. Load the document image.
2. Convert the image into grayscale.
3. Apply Gaussian Blur to reduce image noise.
4. Apply Canny Edge Detection to identify document edges.
5. Apply Morphological Closing to connect broken edges.
6. Find contours in the processed image.
7. Detect the largest contour as the possible document boundary.
8. Draw the detected boundary on the original image.
9. Display the final output using Gradio.

### Application Features

- Upload and process a single document image.
- View the original image and detected document boundary.
- Process multiple document images.
- Process sample dataset images through batch processing.
- Save intermediate and final processing results.

## 3. Dataset

The project includes **12 locally generated sample document images** with different image conditions.

The dataset contains examples of:

- Straight document images.
- Tilted document images.
- Images with shadows.
- Images with uneven lighting.
- Different document backgrounds and orientations.

## 4. Batch Processing Challenge

As part of the project challenge, I processed 10 document images and saved four output images for each input.

The four outputs include:

1. Original Image
2. Edge Detection
3. Morphological Output
4. Final Boundary Detection

**Total Output Images: 40**

Each image's results are saved in separate folders inside the `outputs/` directory.

## 5. Best Results

The combination that gave the best results in this project was:

**Grayscale + Gaussian Blur + Canny Edge Detection + Morphological Closing + Largest Contour Detection**

This combination worked well because grayscale simplified image processing, Gaussian Blur reduced noise, Canny detected document edges, and Morphological Closing helped connect broken edges.

Finally, contour detection helped identify the largest possible document boundary and draw it on the original image.

## 6. Challenges Faced

During document boundary detection, I faced some challenges:

- **Shadows:** Shadows sometimes created extra edges and affected boundary detection.
- **Uneven Lighting:** Different brightness levels made it difficult to identify clear document edges.
- **Blurry Images:** Blurred document boundaries were harder to detect accurately.
- **Tilted Documents:** Some tilted documents produced incomplete or distorted contours.
- **Background Objects:** Sometimes background objects created larger contours than the actual document.
- **Broken Edges:** Some document edges were not fully connected, so Morphological Closing was used to improve edge connectivity.

These challenges helped me understand how image quality and preprocessing techniques affect edge and contour detection.

## 7. Technologies Used

- Python
- OpenCV
- NumPy
- Gradio

## 8. Project Structure

```text
Document-Boundary-Detection/
│
├── app.py
├── create_boundary_dataset.py
├── requirements.txt
├── README.md
│
├── dataset/
│   ├── document images
│
└── outputs/
    ├── image_1/
    ├── image_2/
    ├── image_3/
    ├── ...
    └── image_10/
```

## 9. How to Run the Project

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run the Application

```bash
python app.py
```

### Step 3: Open Gradio

After running the application, open the local Gradio URL displayed in the terminal.

Upload a document image and process it to view the detected boundary.

## Conclusion

Day 14 helped me understand how edge detection and morphological operations work in image processing. By building the Document Boundary Detection Tool, I applied these concepts in a practical OpenCV project and learned how to detect document boundaries, process multiple images, and save intermediate and final results.