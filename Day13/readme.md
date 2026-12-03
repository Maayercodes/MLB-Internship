# Day 13: Image Transformations & Image Enhancement

## Overview
Today, I learned about image transformations and enhancement techniques using Python and OpenCV. I practiced different operations to change image position, size, angle, and perspective. I also applied enhancement techniques to improve image quality, reduce noise, and make documents clearer and easier to read.

## 1. Image Transformations

- **Translation:** Moved an image horizontally and vertically from its original position.
- **Rotation:** Rotated an image at a specific angle.
- **Scaling:** Increased and decreased the size of an image.
- **Affine Transformation:** Changed the position, rotation, and shape of an image while preserving parallel lines.
- **Perspective Transformation:** Corrected the perspective of tilted documents to make them look straight.

## 2. Image Enhancement Techniques

- **Grayscale:** Converted colored images into black and white to simplify image processing.
- **Brightness Adjustment:** Increased or decreased image brightness to make dark images clearer.
- **Contrast Adjustment:** Improved the difference between light and dark areas to make text more visible.
- **Gaussian Blur:** Reduced image noise and small details using a smooth blur.
- **Median Blur:** Removed salt-and-pepper noise while preserving edges.
- **Bilateral Filter:** Reduced noise while keeping important edges and text details sharp.
- **Image Sharpening:** Enhanced edges and text details to improve image clarity.

## 3. Biggest Impact on Document Quality

Perspective Transformation had the biggest impact on document quality because it corrected tilted documents and converted them into straight, properly aligned images.

Brightness and contrast adjustment also helped improve text visibility, while denoising and sharpening made the documents clearer and easier to read.

## 4. Challenges Faced

- Understanding how different image transformations work.
- Selecting the correct coordinates for perspective transformation.
- Maintaining image quality while resizing and rotating images.
- Finding the right parameters for brightness, contrast, and filtering techniques.
- Reducing noise without making document text blurry.
- Handling different image formats, including PDF files that require conversion before OpenCV processing.

## 5. Tools & Libraries Used

- Python
- OpenCV
- NumPy
- Matplotlib
- PyMuPDF (for reading PDF pages)

## Conclusion

Day 13 helped me understand how image transformations and enhancement techniques work in computer vision. I learned how to correct tilted documents, adjust image properties, reduce noise, and improve overall image quality using OpenCV.