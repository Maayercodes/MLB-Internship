# Day 11: Object Detection & YOLO – Helmet Detection System

## Project Overview

This project focuses on understanding Object Detection using YOLO (You Only Look Once). A pre-trained YOLO11 model is used to detect people wearing helmets and people without helmets in images.

The project also includes a simple Gradio web application that allows users to upload an image and view the detection results with bounding boxes and confidence scores.

**Note:** This project focuses on inference using a pre-trained model. No model training or fine-tuning was performed.

## 1. What is Object Detection?

Object Detection is a computer vision task that identifies objects in an image and determines their locations.

It provides:
- Object class or label.
- Bounding boxes around detected objects.
- Confidence scores showing how confident the model is about its predictions.

For example, a helmet detection system can identify people wearing helmets and people without helmets in an image.

## 2. Object Detection vs Image Classification

| Image Classification | Object Detection |
|---|---|
| Identifies what an image contains. | Identifies objects and their locations. |
| Assigns a label to the entire image. | Draws bounding boxes around individual objects. |
| Does not provide object locations. | Provides object locations and confidence scores. |

## 3. What is YOLO?

YOLO stands for **You Only Look Once**. It is a real-time object detection algorithm that detects objects in images or videos in a single forward pass.

YOLO can:
- Identify multiple objects in an image.
- Predict bounding boxes.
- Assign class labels.
- Calculate confidence scores.

In this project, a pre-trained YOLO11 model is used for helmet detection.

## 4. Dataset Used

**Dataset:** Hard Hat Workers Dataset

The dataset was obtained from a publicly available Roboflow Universe dataset.

Dataset structure:
- Training images: 299
- Validation images: 100
- Annotation format: YOLO
- Dataset configuration: `data.yaml`

The dataset contains images of workers and helmet-related annotations.

## 5. Objects Detected

The helmet detection model uses two classes:

- **With Helmet:** Detects people wearing safety helmets.
- **Without Helmet:** Detects people not wearing safety helmets.

The model predicts bounding boxes and confidence scores for detected objects.

## 6. Project Workflow

1. Loaded the pre-trained YOLO11 helmet detection model.
2. Loaded sample images for testing.
3. Applied object detection using the model.
4. Generated bounding boxes around detected objects.
5. Displayed class labels and confidence scores.
6. Saved annotated detection images in the `outputs/` folder.
7. Tested the model through a Gradio web application.

## 7. Detection Results and Observations

The model was tested on sample images to observe its helmet detection performance.

Observations:
- The model successfully detected people wearing helmets.
- It also identified people without helmets.
- Bounding boxes helped visualize the location of detected objects.
- Confidence scores provided an indication of prediction certainty.
- Detection results varied depending on image quality, object visibility, and camera angle.

Five sample detection images were generated and saved in the `outputs/` folder.

## 8. Gradio Web Application

A simple Gradio web application was developed to make the helmet detection system easy to use.

How it works:

1. The user opens the Gradio application.
2. Uploads an image.
3. Clicks the detection button.
4. The application passes the image to the pre-trained YOLO11 model.
5. The model detects people with and without helmets.
6. The application displays the annotated image with bounding boxes, labels, and confidence scores.

## 9. Technologies Used

- Python
- Ultralytics YOLO11
- OpenCV
- Matplotlib
- Gradio
- Jupyter Notebook

## 10. Project Structure

```text
Day11/
│
├── dataset/
│   ├── train/
│   ├── valid/
│   └── data.yaml
│
├── sample_images/
├── outputs/
│
├── helmet_detection.ipynb
├── helmet_yolo11s.pt
├── app.py
├── requirements.txt
└── README.md
```

## 11. How to Run the Project

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run the Jupyter Notebook

Open `helmet_detection.ipynb` in Jupyter Notebook or VS Code and execute the cells.

### Step 3: Run the Gradio Application

```bash
python app.py
```

Open the local URL displayed in the terminal and upload an image to test helmet detection.

## Conclusion

This project provided practical experience with Object Detection and YOLO11. It helped demonstrate how pre-trained computer vision models can identify objects, generate bounding boxes, and produce confidence scores.

The Gradio application also provided a simple interactive interface for testing helmet detection on custom images.