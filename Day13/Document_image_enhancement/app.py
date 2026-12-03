import os
import cv2
import gradio as gr

from utils.image_loader import (
    list_sample_images,
    load_image_bgr,
    bgr_to_rgb,
    rgb_to_bgr,
    get_image_dimensions,
)
from utils.image_processor import process_document
from utils.comparison import create_before_after_comparison

# Project paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_DIR = os.path.join(BASE_DIR, "input_images")
OUTPUT_ENHANCED_DIR = os.path.join(BASE_DIR, "outputs", "enhanced")
OUTPUT_PERSPECTIVE_DIR = os.path.join(BASE_DIR, "outputs", "perspective_corrected")
OUTPUT_COMPARISON_DIR = os.path.join(BASE_DIR, "outputs", "comparisons")

os.makedirs(OUTPUT_ENHANCED_DIR, exist_ok=True)
os.makedirs(OUTPUT_PERSPECTIVE_DIR, exist_ok=True)
os.makedirs(OUTPUT_COMPARISON_DIR, exist_ok=True)

SAMPLE_FILES = list_sample_images(INPUT_DIR)
DEFAULT_SAMPLE = SAMPLE_FILES[0] if SAMPLE_FILES else None


def load_sample_preview(sample_name):
    """Load the selected sample image and switch the active source to Built-in Sample."""
    if not sample_name:
        return None, "N/A", "Built-in Sample", "Please choose a sample image."

    sample_path = os.path.join(INPUT_DIR, sample_name)
    image_bgr = load_image_bgr(sample_path)
    if image_bgr is None:
        return None, "N/A", "Built-in Sample", f"Could not load sample: {sample_name}"

    dims = get_image_dimensions(image_bgr)
    return (
        bgr_to_rgb(image_bgr),
        dims,
        "Built-in Sample",
        f"Ready: {sample_name} ({dims})",
    )


def on_upload_change(uploaded_rgb):
    """Switch active image source automatically when the user uploads or clears an image."""
    if uploaded_rgb is not None:
        return "Uploaded Image", "Uploaded image ready. Click 'Enhance Document' to process it."
    return "Built-in Sample", "Upload cleared. Switched back to Built-in Sample."


def run_enhancement(
    source_mode,
    sample_name,
    uploaded_rgb,
    enable_perspective,
    enable_grayscale,
    denoise_method,
    brightness,
    contrast,
    enable_sharpening,
):
    """Run the enhancement pipeline on the selected image source."""
    if source_mode == "Uploaded Image":
        if uploaded_rgb is None:
            return (
                None, None, None, None, "N/A", "N/A",
                "Please upload an image or switch to 'Built-in Sample'.", None,
            )
        image_bgr = rgb_to_bgr(uploaded_rgb)
        source_name = "uploaded_document.jpg"
    else:
        if not sample_name:
            return (
                None, None, None, None, "N/A", "N/A",
                "Please choose a sample image.", None,
            )
        sample_path = os.path.join(INPUT_DIR, sample_name)
        image_bgr = load_image_bgr(sample_path)
        source_name = sample_name

    if image_bgr is None:
        return None, None, None, None, "N/A", "N/A", "Could not read the selected image.", None

    result = process_document(
        image_bgr=image_bgr,
        enable_perspective=enable_perspective,
        enable_grayscale=enable_grayscale,
        denoise_method=denoise_method,
        brightness=int(brightness),
        contrast=float(contrast),
        enable_sharpening=enable_sharpening,
    )

    if result is None:
        return None, None, None, None, "N/A", "N/A", "Enhancement failed.", None

    original_bgr = result["original"]
    perspective_bgr = result["perspective_corrected"]
    enhanced_img = result["enhanced"]

    comparison_bgr = create_before_after_comparison(
        original_bgr=original_bgr,
        enhanced_img=enhanced_img,
        left_label="Original",
        right_label="Final Enhanced",
    )

    # Save outputs and verify cv2.imwrite() return values
    stem = os.path.splitext(source_name)[0]
    enhanced_path = os.path.join(OUTPUT_ENHANCED_DIR, f"{stem}_enhanced.jpg")
    perspective_path = os.path.join(OUTPUT_PERSPECTIVE_DIR, f"{stem}_perspective.jpg")
    comparison_path = os.path.join(OUTPUT_COMPARISON_DIR, f"{stem}_comparison.jpg")

    saved_enhanced = cv2.imwrite(enhanced_path, enhanced_img)
    saved_perspective = cv2.imwrite(perspective_path, perspective_bgr)
    saved_comparison = True
    if comparison_bgr is not None:
        saved_comparison = cv2.imwrite(comparison_path, comparison_bgr)

    orig_dims = get_image_dimensions(original_bgr)
    enh_dims = get_image_dimensions(enhanced_img)

    if not saved_enhanced:
        return (
            bgr_to_rgb(original_bgr),
            bgr_to_rgb(perspective_bgr),
            bgr_to_rgb(enhanced_img),
            bgr_to_rgb(comparison_bgr),
            orig_dims,
            enh_dims,
            f"Processed {source_name}, but failed to save enhanced output to disk.",
            None,
        )

    save_warning = ""
    if not saved_perspective or not saved_comparison:
        save_warning = " (Warning: some extra output files could not be saved)"

    status = f"Done: {source_name} [{source_mode}]{save_warning} | {result['status_message']}"

    return (
        bgr_to_rgb(original_bgr),
        bgr_to_rgb(perspective_bgr),
        bgr_to_rgb(enhanced_img),
        bgr_to_rgb(comparison_bgr),
        orig_dims,
        enh_dims,
        status,
        enhanced_path,
    )


def reset_settings():
    """Reset enhancement settings to beginner-friendly defaults."""
    return True, True, "Bilateral", 10, 1.15, True


def build_app():
    """Build a clean, beginner-friendly Gradio Blocks interface."""
    with gr.Blocks(title="Document Image Enhancement Tool") as demo:
        gr.Markdown(
            """
            # Document Image Enhancement Tool
            Straighten tilted documents and improve text clarity in four simple steps.
            """
        )

        with gr.Row():
            # Left Column: Steps 1, 2, and 3
            with gr.Column(scale=4):
                gr.Markdown("### Step 1: Choose an Image")
                source_mode = gr.Radio(
                    choices=["Built-in Sample", "Uploaded Image"],
                    value="Built-in Sample",
                    label="Image Source",
                )
                sample_dropdown = gr.Dropdown(
                    choices=SAMPLE_FILES,
                    value=DEFAULT_SAMPLE,
                    label="Choose a Sample Image",
                )
                sample_preview = gr.Image(
                    label="Sample Preview",
                    height=240,
                    interactive=False,
                )
                sample_dims_box = gr.Textbox(
                    label="Image Size",
                    value="N/A",
                    interactive=False,
                )
                upload_input = gr.Image(
                    label="Or Upload Your Image",
                    type="numpy",
                    height=160,
                )

                gr.Markdown("### Step 2: Adjust Settings")
                enable_perspective = gr.Checkbox(
                    label="Straighten Tilted Document (Perspective Fix)",
                    value=True,
                )
                enable_grayscale = gr.Checkbox(
                    label="Convert to Grayscale",
                    value=True,
                )
                denoise_method = gr.Dropdown(
                    choices=["None", "Gaussian", "Median", "Bilateral"],
                    value="Bilateral",
                    label="Remove Noise",
                )
                brightness_slider = gr.Slider(
                    minimum=-100,
                    maximum=100,
                    value=10,
                    step=1,
                    label="Adjust Brightness",
                )
                contrast_slider = gr.Slider(
                    minimum=0.5,
                    maximum=2.5,
                    value=1.15,
                    step=0.05,
                    label="Adjust Contrast",
                )
                enable_sharpening = gr.Checkbox(
                    label="Sharpen Image",
                    value=True,
                )

                gr.Markdown("### Step 3: Enhance Image")
                with gr.Row():
                    process_btn = gr.Button("Enhance Document", variant="primary", size="lg")
                    reset_btn = gr.Button("Reset Settings", variant="secondary")

            # Right Column: Step 4 (Results)
            with gr.Column(scale=6):
                gr.Markdown("### Step 4: View Results")

                with gr.Row():
                    original_out = gr.Image(label="Original Image", height=420)
                    enhanced_out = gr.Image(label="Enhanced Image", height=420)

                with gr.Row():
                    orig_dims_out = gr.Textbox(label="Original Size", interactive=False)
                    enh_dims_out = gr.Textbox(label="Enhanced Size", interactive=False)

                status_out = gr.Textbox(label="Status", interactive=False)
                download_btn = gr.DownloadButton(
                    label="Download Enhanced Image",
                    variant="primary",
                )

                with gr.Accordion("Before & After Comparison / Perspective View", open=False):
                    comparison_out = gr.Image(label="Side-by-Side Comparison", height=380)
                    perspective_out = gr.Image(label="Perspective-Corrected Image", height=340)

        # Connect UI events
        sample_dropdown.change(
            fn=load_sample_preview,
            inputs=[sample_dropdown],
            outputs=[sample_preview, sample_dims_box, source_mode, status_out],
        )

        upload_input.change(
            fn=on_upload_change,
            inputs=[upload_input],
            outputs=[source_mode, status_out],
        )

        process_inputs = [
            source_mode,
            sample_dropdown,
            upload_input,
            enable_perspective,
            enable_grayscale,
            denoise_method,
            brightness_slider,
            contrast_slider,
            enable_sharpening,
        ]
        process_outputs = [
            original_out,
            perspective_out,
            enhanced_out,
            comparison_out,
            orig_dims_out,
            enh_dims_out,
            status_out,
            download_btn,
        ]

        process_btn.click(
            fn=run_enhancement,
            inputs=process_inputs,
            outputs=process_outputs,
        )

        reset_btn.click(
            fn=reset_settings,
            inputs=[],
            outputs=[
                enable_perspective,
                enable_grayscale,
                denoise_method,
                brightness_slider,
                contrast_slider,
                enable_sharpening,
            ],
        )

        # Load and process the first sample automatically on startup
        demo.load(
            fn=load_sample_preview,
            inputs=[sample_dropdown],
            outputs=[sample_preview, sample_dims_box, source_mode, status_out],
        ).then(
            fn=run_enhancement,
            inputs=process_inputs,
            outputs=process_outputs,
        )

    return demo


if __name__ == "__main__":
    app = build_app()
    app.launch()
