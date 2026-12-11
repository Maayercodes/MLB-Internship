# Real-Time Video Processing Tool

A simple, beginner-friendly Python application built with **OpenCV** and **Gradio** that processes recorded videos and live webcam frames using edge detection.

---

## 1. Project Overview

This tool applies a classic 3-step OpenCV image processing pipeline to every frame of a video or webcam stream:

`Original Frame → Grayscale → Gaussian Blur → Canny Edge Detection → Processed Frame`

---

## 2. Main Features

- **Recorded Video Processing**: Upload an MP4 or AVI video, view the original and edge-detected videos side by side, and download the processed MP4 file.
- **Live Webcam Processing**: Stream frames from your webcam, view the original and edge-detected frames, and start or stop processing anytime.
- **Single-File Codebase**: All application logic is kept simple and readable inside `app.py`.

---

## 3. Technologies Used

- **Python**
- **OpenCV (`opencv-python`)**
- **Gradio (`gradio`)**
- **NumPy (`numpy`)**

---

## 4. Installation Steps

1. Open a terminal and navigate to the project folder:
   ```bash
   cd Real_Time_Video_Processing
   ```
2. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```

---

## 5. How to Run the Application

```bash
python app.py
```

Open the local URL printed in the terminal (for example, `http://127.0.0.1:7860`) in your web browser.

---

## 6. How to Upload and Process a Video

1. Open the **Recorded Video Processing** tab.
2. Upload an MP4 or AVI file using the **Upload Recorded Video** box.
3. Click **Process Video**.
4. View the **Original Video** and **Processed Video (Canny Edges)** once processing finishes.

---

## 7. How to Use the Webcam Feature

1. Open the **Live Webcam Processing** tab.
2. Click the camera icon in **Live Webcam Input** and allow browser camera access.
3. Use **Start Webcam Processing** and **Stop Processing** to control live edge detection.

---

## 8. How to Download the Processed Video

After processing a recorded video in Tab 1, click **Download Processed Video** below the status box. The output MP4 is also saved inside the `outputs/` folder.
