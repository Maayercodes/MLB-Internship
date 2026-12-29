# Day 18 – Feature Detection and Feature Matching

## Overview

Day 18 focuses on Feature Detection and Feature Matching using Python and OpenCV.

Feature detection identifies important points in images, while feature matching finds corresponding points between two images. These techniques are widely used in image stitching, object recognition, image alignment, augmented reality, and visual localization.

This project covers Harris Corner Detection, SIFT, ORB, Brute Force Matcher, KNN Matcher, and a Gradio-based Image Feature Matching System.

## Learning Objectives

- Understand image features, keypoints, and descriptors.
- Learn Harris Corner Detection.
- Understand SIFT and ORB algorithms.
- Learn the difference between feature detection methods.
- Understand Brute Force Matcher and KNN Matcher.
- Apply good match filtering using the ratio test.
- Visualize detected keypoints and matched features.
- Compare Harris and ORB performance.
- Build an interactive feature matching application using Gradio.

## 1. Feature Detection

Image features are important visual points or patterns that help identify and compare images.

### Keypoints and Descriptors

- **Keypoints:** Important locations in an image, such as corners and distinctive points.
- **Descriptors:** Numerical representations of the visual information around keypoints, used for matching.

### Harris Corner Detection

Harris Corner Detection identifies corners in an image where two edges meet.

OpenCV function:

```python
cv2.cornerHarris()
```

Important parameters:

- `blockSize`: Neighborhood size.
- `ksize`: Sobel operator aperture size.
- `k`: Harris detector parameter.

### SIFT (Scale-Invariant Feature Transform)

SIFT detects distinctive image keypoints and generates descriptors.

Features:

- Handles image scale changes.
- Handles image rotation.
- Generates distinctive descriptors.
- Useful for robust feature matching.

OpenCV function:

```python
cv2.SIFT_create()
```

### ORB (Oriented FAST and Rotated BRIEF)

ORB is a fast feature detection and description algorithm.

Features:

- Uses FAST for keypoint detection.
- Uses BRIEF-based binary descriptors.
- Supports rotation handling.
- Suitable for real-time applications.

OpenCV function:

```python
cv2.ORB_create()
```

### Comparison of Feature Detection Methods

| Method | Keypoint Detection | Descriptors | Main Use |
|---|---|---|---|
| Harris | Yes | No | Corner detection |
| SIFT | Yes | Yes | Robust feature matching |
| ORB | Yes | Yes | Fast feature matching |

## 2. Feature Matching

Feature matching identifies corresponding keypoints between two images.

### Brute Force Matcher

Brute Force Matcher compares descriptors from two images to find matching features.

For ORB, Hamming distance is used:

```python
bf = cv2.BFMatcher(cv2.NORM_HAMMING)
```

### KNN Matcher

K-Nearest Neighbors Matcher finds the nearest descriptor matches.

```python
matches = bf.knnMatch(des1, des2, k=2)
```

### Good Match Filtering

The Lowe's ratio test filters weak and ambiguous matches.

```python
good_matches = []

for m, n in matches:

    if m.distance < 0.75 * n.distance:
        good_matches.append(m)
```

### Applications

- Image stitching.
- Object recognition.
- Augmented reality.
- Image alignment.
- Visual localization.
- Robotics and tracking.

## 3. Coding Practice

All coding exercises are included in:

`Coding_Practice/feature_detection_matching.ipynb`

### Tasks Completed

1. Imported required OpenCV and Python libraries.
2. Created image and output directories.
3. Loaded two similar images.
4. Converted images into grayscale.
5. Applied Harris Corner Detection.
6. Detected corners in both images.
7. Initialized the ORB detector.
8. Detected ORB keypoints and descriptors.
9. Visualized detected keypoints.
10. Matched features using Brute Force Matcher.
11. Displayed matched keypoints.
12. Applied KNN Matcher.
13. Filtered good matches using the ratio test.
14. Visualized good feature matches.
15. Compared Harris and ORB detection performance.
16. Visualized feature detection comparison.
17. Tested ORB matching on 10 image pairs.
18. Saved matched feature visualizations.
19. Generated a CSV comparison report.

### Performance Comparison

Harris and ORB were compared using:

- Number of detected features.
- Detection execution time.
- Visual representation of detected points.

**Observation:** Harris is useful for detecting image corners, while ORB provides both keypoints and descriptors, making it suitable for feature matching.

Note that Harris corner counts and ORB keypoint counts are not exactly equivalent measurements.

## 4. Mini Project – Image Feature Matching System

### Project Description

An interactive image matching application was developed using Python, OpenCV, and Gradio.

The application accepts two images, detects their ORB keypoints, matches the corresponding descriptors, and displays the matched features.

### Features

- Upload two input images.
- Detect keypoints using ORB.
- Generate feature descriptors.
- Match features using Brute Force Matcher.
- Apply KNN matching.
- Filter good matches using the ratio test.
- Draw and display matched features.
- Display total keypoints in Image 1.
- Display total keypoints in Image 2.
- Display the total number of good matches.

### Technologies Used

- Python
- OpenCV
- NumPy
- Gradio
- Matplotlib

### How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open the local Gradio URL in your browser.

For a temporary public link:

```python
app.launch(share=True)
```

## 5. Dataset

The project uses 10 pairs of similar images (20 images in total).

Dataset examples include:

- Different views of buildings.
- Objects photographed from different angles.
- Book covers.
- Product images.
- Logos.
- Landmarks.

The images are used to test feature detection and matching under different viewpoints and visual conditions.

## 6. Project Structure

```text
Day-18/
│
├── Coding_Practice/
│   ├── images/
│   │   └── 10 Image Pairs
│   │
│   ├── outputs/
│   │   ├── Matched Feature Images
│   │   └── feature_matching_results.csv
│   │
│   └── feature_detection_matching.ipynb
│
├── Mini_Project/
│   ├── app.py
│   ├── requirements.txt
│   └── outputs/
│
└── README.md
```

## 7. Results and Observations

- Harris Corner Detection successfully identifies corner points in images.
- ORB detects keypoints and generates descriptors for feature matching.
- Brute Force Matcher compares image descriptors.
- KNN Matcher identifies nearest descriptor matches.
- The ratio test helps filter ambiguous matches.
- Similar images generally provide more useful matching features.
- Image viewpoint, lighting, rotation, and texture can affect matching results.

## 8. Challenges Faced

- Understanding the difference between keypoints and descriptors.
- Selecting appropriate Harris detector parameters.
- Visualizing detected keypoints.
- Matching descriptors between two images.
- Filtering incorrect matches.
- Handling images with insufficient features.
- Comparing feature detection performance.

## 9. Future Improvements

- Add SIFT-based feature matching.
- Add image stitching functionality.
- Improve matching using RANSAC and homography.
- Add support for more image pairs.
- Improve the Gradio interface.
- Add downloadable matching result images.
- Compare ORB and SIFT matching performance.

## 10. Conclusion

Day 18 introduced feature detection and feature matching techniques in Computer Vision.

Harris Corner Detection, SIFT, and ORB were explored, along with Brute Force Matcher and KNN Matcher. ORB was implemented to detect and match features between similar images.

Finally, an Image Feature Matching System was developed using Python, OpenCV, and Gradio to compare two images and visualize their matching features.

---

**Technologies:** Python | OpenCV | NumPy | Matplotlib | Gradio