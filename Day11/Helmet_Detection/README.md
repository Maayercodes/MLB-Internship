# Helmet Detection System Using YOLO11

## 1. Project Overview
The **Helmet Detection System Using YOLO11** is a beginner-friendly Computer Vision mini project that detects whether people are wearing safety helmets (`With Helmet` vs. `Without Helmet`) using a pre-trained **YOLO11** object detection model.

> **Important Note:** This project uses **already-trained YOLO11 weights (`helmet_yolo11s.pt`)** for inference only. It does **not** involve training or fine-tuning a model.

## 2. Objectives
- Download and inspect a public Helmet / Hard Hat Detection dataset in YOLO format.
- Understand how YOLO annotations (`<class_id> <x_center> <y_center> <width> <height>`) and `data.yaml` work.
- Load and run inference with a pre-trained YOLO11 helmet detection model.
- Save annotated detection images with bounding boxes, class labels, and confidence scores.
- Build a clean, beginner-friendly Gradio web application in `app.py`.

## 3. Technologies Used
- **Python 3.10**
- **Ultralytics YOLO11**
- **OpenCV (`cv2`)**
- **Matplotlib**
- **Gradio**
- **Jupyter Notebook**

## 4. Model & Dataset Sources
- **Pre-trained Model:** `nnsohamnn/helmet-detection-yolo11` (`yolov11s(80 epochs).pt`, saved locally as `helmet_yolo11s.pt`) from Hugging Face (`https://huggingface.co/nnsohamnn/helmet-detection-yolo11`).
  - **Verified Classes:** `{0: 'With Helmet', 1: 'Without Helmet'}`
- **Dataset:** Hard Hat Workers (`joseph-nelson/hard-hat-workers`, Version 14, Public Domain) from Roboflow Universe (`https://universe.roboflow.com/joseph-nelson/hard-hat-workers/dataset/14`), downloaded in YOLO format (`299` training images, `100` validation images, `data.yaml` with `nc: 1`, `names: ['head']`).

## 5. Project Folder Structure
```text
Day11_Helmet_Detection/
├── dataset/
│   ├── train/ (images/ & labels/)
│   ├── valid/ (images/ & labels/)
│   └── data.yaml
├── sample_images/
│   └── sample_1.jpg ... sample_5.jpg
├── outputs/
│   └── detected_sample_1.jpg ... detected_sample_5.jpg
├── helmet_yolo11s.pt
├── helmet_detection.ipynb
├── app.py
├── requirements.txt
└── README.md
```

## 6. Installation Instructions
1. Navigate to the `Day11_Helmet_Detection` folder:
   ```bash
   cd Day11_Helmet_Detection
   ```
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 7. How to Run the Jupyter Notebook
```bash
python -m jupyter notebook helmet_detection.ipynb
```
Run the cells top-to-bottom to inspect the dataset, load `helmet_yolo11s.pt`, run inference on the sample images, and view the saved results.

## 8. How to Launch the Gradio Application
```bash
python app.py
```
Open the local URL printed in your terminal (for example, `http://127.0.0.1:7860`) in your web browser, upload an image, and click **Detect Objects**.

## 9. Sample Detection Results & Brief Prediction Analysis
Running `helmet_yolo11s.pt` (`conf=0.25`) on `sample_1.jpg` through `sample_5.jpg` produced the following actual results (saved in `outputs/`):
- `sample_1.jpg`: `Without Helmet` (`0.86`, `0.69`, `0.55`, `0.38`)
- `sample_2.jpg`: `With Helmet` (`0.91`, `0.88`, `0.83`)
- `sample_3.jpg`: No objects detected above `0.25`
- `sample_4.jpg`: No objects detected above `0.25`
- `sample_5.jpg`: `With Helmet` (`0.85`)

## 10. Project Limitations
- Detection accuracy depends on image angle, head size, and lighting: small or distant workers (`sample_3.jpg`, `sample_4.jpg`) were missed at `conf=0.25`.
- Because we are using an external pre-trained model without fine-tuning it on this specific `dataset/`, some domain mismatch is expected.
