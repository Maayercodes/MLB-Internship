# Import required libraries for YOLO11 inference, OpenCV, and Gradio UI
import os
import cv2
import gradio as gr
from ultralytics import YOLO

# Load the pre-trained YOLO11 Helmet Detection model once when the app starts
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "helmet_yolo11s.pt")
model = YOLO(MODEL_PATH)


# Run YOLO11 helmet detection on the uploaded image
def detect_objects(image):
    if image is None:
        return None, "Please upload an image before clicking Detect Objects."

    try:
        # Convert Gradio RGB image to BGR for OpenCV and YOLO
        image_bgr = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        # Run inference with a confidence threshold of 0.25
        results = model(image_bgr, conf=0.25, verbose=False)
        result = results[0]

        # Plot bounding boxes, class labels, and confidence scores
        annotated_bgr = result.plot()
        annotated_rgb = cv2.cvtColor(annotated_bgr, cv2.COLOR_BGR2RGB)

        # Build a simple summary of detected objects
        if len(result.boxes) == 0:
            summary = "No helmet or head objects detected above confidence 0.25."
        else:
            lines = []
            for box in result.boxes:
                cls_id = int(box.cls[0])
                cls_name = model.names[cls_id]
                conf = float(box.conf[0])
                lines.append(cls_name + " (" + str(round(conf, 2)) + ")")
            summary = "Detected: " + ", ".join(lines)

        return annotated_rgb, summary

    except Exception:
        return None, "An error occurred while processing the image. Please upload a valid image."


# Build the simple Gradio interface
with gr.Blocks(title="Helmet Detection System") as demo:
    gr.Markdown("# Helmet Detection System")
    gr.Markdown(
        "Upload an image to detect **With Helmet** and **Without Helmet** using a pre-trained "
        "**YOLO11 (`helmet_yolo11s.pt`)** model. Bounding boxes, class labels, and confidence scores are shown on the output image."
    )

    with gr.Row():
        with gr.Column():
            image_input = gr.Image(type="numpy", label="Upload Image")
            detect_button = gr.Button("Detect Objects", variant="primary")
        with gr.Column():
            image_output = gr.Image(label="Detection Result")
            status_output = gr.Textbox(label="Detection Summary / Status", interactive=False)

    detect_button.click(
        fn=detect_objects,
        inputs=[image_input],
        outputs=[image_output, status_output],
    )


if __name__ == "__main__":
    demo.launch()
