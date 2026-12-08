import os
import time
import cv2
import gradio as gr

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VIDEOS_DIR = os.path.join(BASE_DIR, "videos")
OUTPUTS_DIR = os.path.join(BASE_DIR, "outputs")

os.makedirs(VIDEOS_DIR, exist_ok=True)
os.makedirs(OUTPUTS_DIR, exist_ok=True)


def process_frame(frame_bgr, blur_intensity=5, canny_min=100, canny_max=200):
    """
    Apply the beginner OpenCV pipeline to a single BGR frame:
    Original Frame -> Grayscale -> Gaussian Blur -> Canny Edge Detection.
    """
    # Make sure Gaussian Blur kernel size is a positive odd integer
    kernel_size = int(blur_intensity)
    if kernel_size < 1:
        kernel_size = 1
    if kernel_size % 2 == 0:
        kernel_size += 1

    # Ensure Canny minimum threshold does not exceed maximum threshold
    low_thresh = int(canny_min)
    high_thresh = int(canny_max)
    if low_thresh > high_thresh:
        low_thresh = high_thresh

    gray = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (kernel_size, kernel_size), 0)
    edges = cv2.Canny(blurred, low_thresh, high_thresh)

    # Convert single-channel edges back to 3-channel BGR for saving and display
    edges_bgr = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    return edges_bgr


def process_recorded_video(video_path):
    """
    Read an uploaded video frame by frame, apply edge detection,
    save a browser-playable WebM preview and a downloadable MP4 file.
    """
    if not video_path or not os.path.isfile(video_path):
        return None, None, None, "Please upload a valid video file first."

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return None, None, None, "Error: Could not open the uploaded video file."

    # Read original video properties
    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps <= 0:
        fps = 24.0

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    if width <= 0 or height <= 0:
        cap.release()
        return None, None, None, "Error: Uploaded video has invalid frame dimensions."

    input_name = os.path.splitext(os.path.basename(video_path))[0]
    mp4_output_path = os.path.join(OUTPUTS_DIR, f"{input_name}_processed.mp4")
    webm_preview_path = os.path.join(OUTPUTS_DIR, f"{input_name}_preview.webm")

    # MP4 writer for downloadable output, WebM (VP80) writer for browser playback
    mp4_writer = cv2.VideoWriter(mp4_output_path, cv2.VideoWriter_fourcc(*"mp4v"), fps, (width, height))
    webm_writer = cv2.VideoWriter(webm_preview_path, cv2.VideoWriter_fourcc(*"VP80"), fps, (width, height))

    if not mp4_writer.isOpened():
        cap.release()
        if webm_writer.isOpened():
            webm_writer.release()
        return None, None, None, "Error: Could not initialize VideoWriter for output MP4."

    frame_count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        processed_frame = process_frame(frame, blur_intensity=5, canny_min=50, canny_max=150)
        mp4_writer.write(processed_frame)
        if webm_writer.isOpened():
            webm_writer.write(processed_frame)
        frame_count += 1

    # Always release VideoCapture and VideoWriters before returning files
    cap.release()
    mp4_writer.release()
    if webm_writer.isOpened():
        webm_writer.release()

    if frame_count == 0 or not os.path.isfile(mp4_output_path):
        return video_path, None, None, "Error: No frames were read from the uploaded video."

    # Use WebM preview if created, otherwise fall back to MP4
    preview_path = webm_preview_path if os.path.isfile(webm_preview_path) and os.path.getsize(webm_preview_path) > 0 else mp4_output_path

    status = (
        f"Done! Processed {frame_count} frames at {fps:.1f} FPS ({width}x{height}). "
        f"Saved MP4 to '{mp4_output_path}'."
    )
    return video_path, preview_path, mp4_output_path, status


def process_webcam_frame(frame_rgb, is_active, blur_intensity, canny_min, canny_max, last_frame_time):
    """
    Process a live webcam frame (RGB) using current slider values
    and calculate actual FPS from frame processing time.
    """
    now = time.time()

    if not is_active:
        return (
            frame_rgb,
            None,
            "Inactive",
            "0.0 FPS",
            "N/A",
            "N/A",
            "N/A",
            now,
        )

    if frame_rgb is None:
        return (
            None,
            None,
            "Active (Waiting for frame)",
            "0.0 FPS",
            "N/A",
            "N/A",
            "N/A",
            now,
        )

    height, width = frame_rgb.shape[:2]
    resolution = f"{width} x {height}"

    frame_bgr = cv2.cvtColor(frame_rgb, cv2.COLOR_RGB2BGR)
    processed_bgr = process_frame(
        frame_bgr,
        blur_intensity=blur_intensity,
        canny_min=canny_min,
        canny_max=canny_max,
    )
    processed_rgb = cv2.cvtColor(processed_bgr, cv2.COLOR_BGR2RGB)

    # Calculate actual FPS from time elapsed since the previous frame
    if last_frame_time is not None and last_frame_time > 0:
        elapsed = now - last_frame_time
        fps_value = 1.0 / elapsed if elapsed > 0 else 0.0
    else:
        fps_value = 0.0

    return (
        frame_rgb,
        processed_rgb,
        "Active",
        f"{fps_value:.1f} FPS",
        f"{width} px",
        f"{height} px",
        resolution,
        now,
    )


def start_webcam():
    """Enable live webcam processing."""
    return True, "Active"


def stop_webcam():
    """Stop live webcam processing."""
    return False, "Inactive"


def build_app():
    """Build the Gradio Blocks interface."""
    with gr.Blocks(title="Real-Time Video Processing Tool") as demo:
        gr.Markdown("# Real-Time Video Processing Tool")
        gr.Markdown("Process recorded videos and webcam frames using OpenCV.")

        # Tab 1: Recorded Video Processing
        with gr.Tab("Recorded Video Processing"):
            with gr.Row():
                video_input = gr.Video(
                    sources=["upload"],
                    label="Upload Recorded Video (MP4, AVI, etc.)",
                )
                process_video_btn = gr.Button("Process Video", variant="primary")

            with gr.Row():
                original_video_out = gr.Video(label="Original Video")
                processed_video_out = gr.Video(label="Processed Video (Canny Edges)")

            video_status = gr.Textbox(label="Status", interactive=False)
            download_video_btn = gr.DownloadButton(
                label="Download Processed Video",
                variant="primary",
            )

            process_video_btn.click(
                fn=process_recorded_video,
                inputs=[video_input],
                outputs=[original_video_out, processed_video_out, download_video_btn, video_status],
            )

        # Tab 2: Live Webcam Processing
        with gr.Tab("Live Webcam Processing"):
            webcam_active = gr.State(True)
            last_frame_time = gr.State(0.0)

            # Live video information bar at the top
            with gr.Row():
                cam_status_box = gr.Textbox(label="Camera Status", value="Active", interactive=False)
                fps_box = gr.Textbox(label="Current FPS", value="0.0 FPS", interactive=False)
                width_box = gr.Textbox(label="Video Width", value="N/A", interactive=False)
                height_box = gr.Textbox(label="Video Height", value="N/A", interactive=False)
                resolution_box = gr.Textbox(label="Resolution", value="N/A", interactive=False)

            with gr.Row():
                start_btn = gr.Button("Start Webcam Processing", variant="primary")
                stop_btn = gr.Button("Stop Processing", variant="secondary")

            # Live adjustment sliders
            with gr.Row():
                blur_slider = gr.Slider(
                    minimum=1,
                    maximum=31,
                    value=5,
                    step=2,
                    label="Gaussian Blur Intensity",
                )
                canny_min_slider = gr.Slider(
                    minimum=0,
                    maximum=255,
                    value=100,
                    step=1,
                    label="Canny Minimum Threshold",
                )
                canny_max_slider = gr.Slider(
                    minimum=0,
                    maximum=255,
                    value=200,
                    step=1,
                    label="Canny Maximum Threshold",
                )

            with gr.Row():
                webcam_input = gr.Image(
                    sources=["webcam"],
                    streaming=True,
                    type="numpy",
                    label="Webcam Stream",
                )
                webcam_original_out = gr.Image(label="Original Webcam Feed")
                webcam_processed_out = gr.Image(label="Canny Edge Detection Output")

            start_btn.click(
                fn=start_webcam,
                inputs=[],
                outputs=[webcam_active, cam_status_box],
            )
            stop_btn.click(
                fn=stop_webcam,
                inputs=[],
                outputs=[webcam_active, cam_status_box],
            )
            webcam_input.stream(
                fn=process_webcam_frame,
                inputs=[
                    webcam_input,
                    webcam_active,
                    blur_slider,
                    canny_min_slider,
                    canny_max_slider,
                    last_frame_time,
                ],
                outputs=[
                    webcam_original_out,
                    webcam_processed_out,
                    cam_status_box,
                    fps_box,
                    width_box,
                    height_box,
                    resolution_box,
                    last_frame_time,
                ],
            )

    return demo


if __name__ == "__main__":
    app = build_app()
    app.launch(theme=gr.themes.Soft(primary_hue="blue", neutral_hue="slate"))
