# Import required libraries for image processing, UI, and file handling
import os
from datetime import date
import cv2
import numpy as np
import gradio as gr

# Set base directory and output folder for saved images
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLKIT_OUTPUT_DIR = os.path.join(BASE_DIR, "Processed_Images", "toolkit_outputs")

if not os.path.exists(TOOLKIT_OUTPUT_DIR):
    os.makedirs(TOOLKIT_OUTPUT_DIR)


# Load and validate an uploaded image file
def load_and_validate_image(image_path):
    if image_path is None or str(image_path).strip() == "":
        return None, "Please upload an image before proceeding."

    if not os.path.exists(str(image_path)):
        return None, "Invalid file. Please upload a valid image."

    image = cv2.imread(str(image_path))
    if image is None or image.size == 0:
        return None, "Invalid file. Please upload a valid image."

    return image, ""


# Convert BGR image to RGB for Gradio display
def convert_for_display(image):
    if len(image.shape) == 2:
        return cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)
    return cv2.cvtColor(image, cv2.COLOR_BGR2RGB)


# Create a side-by-side comparison of two images
def make_side_by_side(left_bgr, right_bgr, left_label, right_label):
    if len(left_bgr.shape) == 2:
        left_bgr = cv2.cvtColor(left_bgr, cv2.COLOR_GRAY2BGR)
    if len(right_bgr.shape) == 2:
        right_bgr = cv2.cvtColor(right_bgr, cv2.COLOR_GRAY2BGR)

    target_height = left_bgr.shape[0]
    right_height = right_bgr.shape[0]
    right_width = right_bgr.shape[1]

    if right_height != target_height:
        new_width = int(right_width * (target_height / right_height))
        if new_width < 1:
            new_width = 1
        right_bgr = cv2.resize(right_bgr, (new_width, target_height))

    left_copy = left_bgr.copy()
    right_copy = right_bgr.copy()
    cv2.putText(left_copy, left_label, (15, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
    cv2.putText(right_copy, right_label, (15, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    combined = np.hstack((left_copy, right_copy))
    return combined


# Save processed image to disk and return its path
def save_processed_image(image, operation_name):
    clean_name = operation_name.lower().replace(" ", "_").replace("(", "").replace(")", "").replace("/", "_")
    filename = "processed_" + clean_name + ".png"
    save_path = os.path.join(TOOLKIT_OUTPUT_DIR, filename)
    cv2.imwrite(save_path, image)
    return save_path


# Preview original image when uploaded
def preview_original_image(image_path):
    try:
        image, error_msg = load_and_validate_image(image_path)
        if error_msg != "":
            return None, error_msg
        display_img = convert_for_display(image)
        height = image.shape[0]
        width = image.shape[1]
        info_msg = "Image loaded successfully! Size: " + str(width) + " x " + str(height) + " pixels."
        return display_img, info_msg
    except Exception:
        return None, "Invalid file. Please upload a valid image."


# Process image based on selected operation and user inputs
def process_image(
    image_path,
    operation,
    resize_width,
    resize_height,
    crop_x1,
    crop_y1,
    crop_x2,
    crop_y2,
    custom_text,
    brightness_value,
    contrast_value,
    show_side_by_side,
):
    try:
        image, error_msg = load_and_validate_image(image_path)
        if error_msg != "":
            return None, None, error_msg, None

        if operation is None or str(operation).strip() == "":
            return convert_for_display(image), None, "Please select an image processing operation.", None

        original_bgr = image.copy()
        result_bgr = image.copy()
        height = image.shape[0]
        width = image.shape[1]

        if operation == "Grayscale":
            result_bgr = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        elif operation == "Resize":
            if resize_width is None or resize_height is None:
                return convert_for_display(original_bgr), None, "Please enter both width and height for resizing.", None
            w = int(resize_width)
            h = int(resize_height)
            if w <= 0 or h <= 0 or w > 5000 or h > 5000:
                return convert_for_display(original_bgr), None, "Width and height must be between 1 and 5000.", None
            result_bgr = cv2.resize(image, (w, h))

        elif operation == "Crop":
            if crop_x1 is None or crop_y1 is None or crop_x2 is None or crop_y2 is None:
                return convert_for_display(original_bgr), None, "Please enter all crop coordinates (X1, Y1, X2, Y2).", None
            x1 = int(crop_x1)
            y1 = int(crop_y1)
            x2 = int(crop_x2)
            y2 = int(crop_y2)
            if x1 < 0 or y1 < 0 or x2 > width or y2 > height or x1 >= x2 or y1 >= y2:
                msg = "Invalid crop coordinates. Use 0 <= X1 < X2 <= " + str(width) + " and 0 <= Y1 < Y2 <= " + str(height) + "."
                return convert_for_display(original_bgr), None, msg, None
            result_bgr = image[y1:y2, x1:x2]

        elif operation == "Rotate 90":
            result_bgr = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)

        elif operation == "Rotate 180":
            result_bgr = cv2.rotate(image, cv2.ROTATE_180)

        elif operation == "Rotate 270":
            result_bgr = cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)

        elif operation == "Flip Horizontal":
            result_bgr = cv2.flip(image, 1)

        elif operation == "Flip Vertical":
            result_bgr = cv2.flip(image, 0)

        elif operation == "Draw Rectangle":
            x1 = width // 6
            y1 = height // 6
            x2 = (width * 5) // 6
            y2 = (height * 5) // 6
            cv2.rectangle(result_bgr, (x1, y1), (x2, y2), (0, 255, 0), 4)

        elif operation == "Draw Circle":
            center_x = width // 2
            center_y = height // 2
            radius = min(width, height) // 4
            cv2.circle(result_bgr, (center_x, center_y), radius, (255, 0, 0), 4)

        elif operation == "Draw Line":
            cv2.line(result_bgr, (20, 20), (width - 20, height - 20), (0, 0, 255), 4)

        elif operation == "Draw Polygon":
            points = np.array(
                [
                    [width // 2, height // 6],
                    [(width * 5) // 6, (height * 3) // 4],
                    [width // 6, (height * 3) // 4],
                ],
                np.int32,
            )
            points = points.reshape((-1, 1, 2))
            cv2.polylines(result_bgr, [points], True, (0, 255, 255), 4)

        elif operation == "Add Custom Text & Date":
            if custom_text is None or str(custom_text).strip() == "":
                return convert_for_display(original_bgr), None, "Please enter custom text before processing.", None
            today_str = "Date: " + str(date.today())
            cv2.putText(result_bgr, str(custom_text).strip(), (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 3)
            cv2.putText(result_bgr, today_str, (30, 95), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)

        elif operation == "Adjust Brightness":
            if brightness_value is None:
                return convert_for_display(original_bgr), None, "Please provide a brightness value.", None
            beta = int(brightness_value)
            result_bgr = cv2.convertScaleAbs(image, alpha=1.0, beta=beta)

        elif operation == "Adjust Contrast":
            if contrast_value is None:
                return convert_for_display(original_bgr), None, "Please provide a contrast value.", None
            alpha = float(contrast_value)
            if alpha <= 0:
                return convert_for_display(original_bgr), None, "Contrast value must be greater than 0.", None
            result_bgr = cv2.convertScaleAbs(image, alpha=alpha, beta=0)

        elif operation == "Convert BGR to RGB":
            result_bgr = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        elif operation == "Compare BGR and RGB":
            rgb_swapped = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            result_bgr = make_side_by_side(image, rgb_swapped, "BGR (OpenCV)", "RGB (Converted)")

        else:
            return convert_for_display(original_bgr), None, "Unknown operation selected.", None

        saved_path = save_processed_image(result_bgr, operation)

        if show_side_by_side and operation != "Compare BGR and RGB":
            display_bgr = make_side_by_side(original_bgr, result_bgr, "Original", "Processed")
            display_output = convert_for_display(display_bgr)
        else:
            display_output = convert_for_display(result_bgr)

        success_msg = "Success! Applied '" + operation + "' and saved image to: " + saved_path
        return convert_for_display(original_bgr), display_output, success_msg, saved_path

    except Exception:
        return None, None, "An unexpected error occurred while processing the image. Please check your inputs and try again.", None


# Build the Gradio web interface
def build_interface():
    operations_list = [
        "Grayscale",
        "Resize",
        "Crop",
        "Rotate 90",
        "Rotate 180",
        "Rotate 270",
        "Flip Horizontal",
        "Flip Vertical",
        "Draw Rectangle",
        "Draw Circle",
        "Draw Line",
        "Draw Polygon",
        "Add Custom Text & Date",
        "Adjust Brightness",
        "Adjust Contrast",
        "Convert BGR to RGB",
        "Compare BGR and RGB",
    ]

    with gr.Blocks(title="OpenCV Image Processing Toolkit") as demo:
        gr.Markdown("# OpenCV Image Processing Toolkit")
        gr.Markdown("Upload an image, choose an OpenCV operation, adjust parameters if needed, and download the result.")

        with gr.Row():
            with gr.Column():
                image_input = gr.Image(type="filepath", label="Upload Image")
                operation_dropdown = gr.Dropdown(
                    choices=operations_list,
                    value="Grayscale",
                    label="Select Processing Operation",
                )
                side_by_side_checkbox = gr.Checkbox(
                    value=False,
                    label="Show Original and Processed Side-by-Side",
                )

                gr.Markdown("### Resize Parameters")
                with gr.Row():
                    resize_width = gr.Number(value=320, label="Width (px)", precision=0)
                    resize_height = gr.Number(value=240, label="Height (px)", precision=0)

                gr.Markdown("### Crop Parameters")
                with gr.Row():
                    crop_x1 = gr.Number(value=50, label="X1", precision=0)
                    crop_y1 = gr.Number(value=50, label="Y1", precision=0)
                    crop_x2 = gr.Number(value=300, label="X2", precision=0)
                    crop_y2 = gr.Number(value=300, label="Y2", precision=0)

                gr.Markdown("### Text, Brightness & Contrast Parameters")
                custom_text = gr.Textbox(value="OpenCV Toolkit", label="Custom Text")
                with gr.Row():
                    brightness_slider = gr.Slider(minimum=-100, maximum=100, value=40, step=5, label="Brightness")
                    contrast_slider = gr.Slider(minimum=0.2, maximum=3.0, value=1.5, step=0.1, label="Contrast")

                process_button = gr.Button("Process Image", variant="primary")

            with gr.Column():
                original_preview = gr.Image(label="Original Image Preview")
                processed_preview = gr.Image(label="Processed Image Preview")
                status_box = gr.Textbox(label="Status / Messages", interactive=False)
                download_file = gr.File(label="Download Processed Image")

        image_input.change(
            fn=preview_original_image,
            inputs=[image_input],
            outputs=[original_preview, status_box],
        )

        process_button.click(
            fn=process_image,
            inputs=[
                image_input,
                operation_dropdown,
                resize_width,
                resize_height,
                crop_x1,
                crop_y1,
                crop_x2,
                crop_y2,
                custom_text,
                brightness_slider,
                contrast_slider,
                side_by_side_checkbox,
            ],
            outputs=[original_preview, processed_preview, status_box, download_file],
        )

    return demo


if __name__ == "__main__":
    app = build_interface()
    app.launch(allowed_paths=[TOOLKIT_OUTPUT_DIR])
