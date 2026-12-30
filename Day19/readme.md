# Day 19 – Image Segmentation

## Overview
Today, I learned the fundamentals of Image Segmentation using OpenCV. I explored how segmentation separates foreground objects from backgrounds by identifying pixels belonging to different regions.

I also studied different thresholding techniques and practiced applying them to document and object images.

## Topics Covered

- Introduction to Image Segmentation
- Image Segmentation vs Object Detection
- Semantic Segmentation
- Instance Segmentation
- Real-world applications of Image Segmentation
- Binary Thresholding
- Adaptive Thresholding
- Otsu Thresholding
- Introduction to Watershed Algorithm
- Foreground and Background Segmentation
- Background Removal using OpenCV

## Coding Practice

Completed hands-on practice in Jupyter Notebook:

1. Loaded images using OpenCV.
2. Converted images into grayscale.
3. Applied Binary Thresholding with different threshold values.
4. Implemented Adaptive Mean and Gaussian Thresholding.
5. Applied Otsu Thresholding with automatic threshold selection.
6. Compared the outputs of all three thresholding techniques.
7. Created foreground masks.
8. Applied masks to separate foreground objects from backgrounds.
9. Saved processed images for comparison.

## Mini Project – Document & Object Segmentation Tool

Built a simple image segmentation application using Python, OpenCV, and Gradio.

### Application Features

- Upload an image for segmentation.
- Apply Binary Thresholding.
- Apply Adaptive Thresholding.
- Apply Otsu Thresholding.
- Display segmentation results for comparison.
- Perform basic foreground and background separation.
- Save the foreground segmentation output.

## Dataset

Created a sample dataset containing 15 images divided into four categories:

| Category | Images |
|---|---:|
| Documents | 5 |
| Plain Background Objects | 5 |
| Uneven Lighting | 3 |
| Shadow Images | 2 |
| **Total** | **15** |

The dataset contains synthetically generated practice images for experimenting with different segmentation techniques.

## Technologies Used

- Python
- OpenCV
- NumPy
- Matplotlib
- Gradio
- Jupyter Notebook

## Key Learnings

- Understood how image segmentation works at the pixel level.
- Learned the difference between semantic and instance segmentation.
- Explored different thresholding methods and their behavior.
- Understood how lighting conditions and shadows affect segmentation results.
- Learned how to create masks and separate foreground objects from backgrounds.
- Practiced comparing and saving image processing outputs.

## Challenges Faced

- Understanding how different threshold values affect image quality.
- Handling uneven lighting and shadows.
- Comparing the results of different thresholding methods.
- Separating foreground objects from backgrounds using binary masks.
- Understanding why a single thresholding technique may not work equally well for every image.

## Project Structure

```text
Day-19/
│
├── sample_images/
│   ├── documents/
│   ├── plain_objects/
│   ├── uneven_lighting/
│   └── shadows/
│
├── outputs/
│
├── image_segmentation.ipynb
├── app.py
├── requirements.txt
└── README.md
```

## Conclusion

Successfully explored the fundamentals of Image Segmentation and practiced multiple thresholding techniques using OpenCV. Also worked on a Document & Object Segmentation Tool to understand how foreground and background separation works in practical computer vision applications.