# Day 16 – Video Processing with OpenCV

## Overview

On Day 16, I learned how to work with video files and real-time webcam streams using OpenCV. I explored how videos are made up of individual frames, how to extract and process those frames, and how to save processed videos.

I also developed a beginner-friendly **Real-Time Video Processing Tool** using OpenCV and Gradio.

## Topics Covered

### 1. Video Processing with OpenCV

- Learned how to read video files using `cv2.VideoCapture()`.
- Understood how to capture and display videos frame by frame.
- Learned how to access video properties such as FPS, width, height, and total frames.
- Calculated video duration using FPS and total frames.
- Learned how to save videos using `cv2.VideoWriter()`.
- Understood the purpose of FourCC codecs.

### 2. Real-Time Video Processing

- Learned how to capture live video using a webcam.
- Processed webcam frames in real time.
- Displayed live video using OpenCV.
- Applied image processing techniques to individual video frames.
- Learned how to display and save processed webcam output.

## OpenCV Video Processing Concepts

### How OpenCV Reads Videos

OpenCV uses `cv2.VideoCapture()` to open a video file or connect to a webcam.

The `cap.read()` method reads the video one frame at a time and returns two values:

- `ret`: Indicates whether the frame was successfully captured.
- `frame`: Contains the actual video frame.

A loop is used to continuously read and process frames until the video ends or the user stops the process.

### What FPS Means

FPS stands for **Frames Per Second**. It represents how many individual frames are displayed in one second of video.

For example:

- 24 FPS: 24 frames per second.
- 30 FPS: 30 frames per second.
- 60 FPS: 60 frames per second.

Higher FPS generally provides smoother motion.

### Video Properties

Learned how to extract important video properties using OpenCV:

- FPS
- Frame Width
- Frame Height
- Total Number of Frames
- Video Duration

## Image Processing Techniques Applied

The following techniques were applied to individual video frames:

| Technique | Purpose |
|---|---|
| Grayscale Conversion | Converts color frames into grayscale. |
| Gaussian Blur | Reduces noise and smooths video frames. |
| Canny Edge Detection | Detects important edges and boundaries. |

The processing pipeline used in the project:

**Original Frame → Grayscale → Gaussian Blur → Canny Edge Detection → Processed Frame**

## Mini Project – Real-Time Video Processing Tool

Developed a beginner-friendly video processing application using Python, OpenCV, and Gradio.

### Project Features

**Recorded Video Processing**

- Upload recorded video files.
- Display the original video.
- Process video frames individually.
- Apply grayscale conversion.
- Apply Gaussian Blur.
- Apply Canny Edge Detection.
- Display the processed video alongside the original.
- Download the processed video.

**Live Webcam Processing**

- Capture live webcam video.
- Display the original webcam feed.
- Display the final Canny edge detection output.
- Show live FPS and video resolution information.
- Adjust Gaussian Blur intensity using a slider.
- Adjust Canny minimum and maximum thresholds.
- Observe changes in processed output using live adjustments.

### Technologies Used

- Python
- OpenCV
- Gradio
- NumPy

### How to Run

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open the local Gradio URL displayed in the terminal.

## Coding Practice Completed

- Read a video using OpenCV.
- Displayed video frame by frame.
- Extracted FPS, width, height, and total frames.
- Calculated video duration.
- Converted video frames into grayscale.
- Applied Canny Edge Detection.
- Saved processed video using VideoWriter.
- Captured live webcam video.
- Applied real-time grayscale and edge detection.

## Challenges Faced

- Understanding how OpenCV reads videos frame by frame.
- Managing video capture and release properly.
- Handling video properties and frame dimensions.
- Maintaining the correct video codec and output format.
- Ensuring processed videos display correctly inside Gradio.
- Working with real-time webcam streaming and frame processing.
- Updating Gaussian Blur and Canny thresholds during live processing.
- Handling webcam access and real-time FPS information.

## Challenge Task – Processing Three Different Videos

Practiced video processing using three different video samples.

For each video:

- Saved the original video.
- Generated and saved the processed video.
- Compared original and processed results.
- Observed differences in grayscale conversion, noise reduction, and edge detection.

## Learning Outcomes

By the end of Day 16, I gained practical experience in:

- Understanding video processing fundamentals.
- Reading and extracting video frames using OpenCV.
- Working with FPS and video properties.
- Processing recorded videos and live webcam feeds.
- Applying Gaussian Blur and Canny Edge Detection to video frames.
- Saving processed videos.
- Building an interactive video processing application using Gradio.

**Day 16 completed – Video Processing with OpenCV and Real-Time Webcam Processing.**