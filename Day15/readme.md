# Day 15 – Contour Detection & Shape Detection using OpenCV

## Overview
This project focuses on learning contour detection and shape detection using OpenCV. It detects object boundaries in images, calculates their area and perimeter, draws bounding rectangles, and identifies basic geometric shapes.

## 1. What are Contours?

Contours are curves that connect continuous points along the boundary of an object in an image.

In simple words, contours help us identify the outline or outer boundary of objects. They are useful for object detection, shape recognition, image analysis, and computer vision applications.

## 2. How Contour Detection Works

Contour detection works by identifying the boundaries of objects in an image.

The following steps are performed in this project:

1. Read the input image using OpenCV.
2. Convert the image into grayscale.
3. Apply thresholding to create a binary image.
4. Use `cv2.findContours()` to detect object boundaries.
5. Draw detected contours using `cv2.drawContours()`.
6. Calculate the area of each contour using `cv2.contourArea()`.
7. Calculate the perimeter using `cv2.arcLength()`.
8. Draw bounding rectangles around detected objects using `cv2.boundingRect()`.
9. Use `cv2.approxPolyDP()` to identify different geometric shapes.

## 3. Shapes Detected by the Program

The program can detect and identify the following basic geometric shapes:

- **Triangle:** An object with three corners.
- **Square:** An object with four equal sides.
- **Rectangle:** An object with four sides and four corners.
- **Circle:** A round object with no corners.

The program also displays the detected shape name, area, and perimeter.

## 4. Challenges Faced

During this task, I faced some challenges:

- Choosing suitable threshold values to separate objects from the background.
- Detecting contours correctly when objects have unclear or overlapping boundaries.
- Identifying shapes accurately using contour approximation.
- Distinguishing between squares and rectangles.
- Handling noise and irregular boundaries that can affect shape detection.

I learned that image quality, threshold values, and contour approximation play an important role in accurate shape detection.

## 5. Technologies Used

- Python
- OpenCV
- NumPy
- Jupyter Notebook
- Gradio (for the interactive application)

## Conclusion

Through this task, I learned how to detect object boundaries using OpenCV, calculate contour properties such as area and perimeter, draw bounding rectangles, and identify basic geometric shapes. This improved my understanding of image processing and fundamental computer vision techniques.