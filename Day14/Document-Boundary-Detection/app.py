import os
import cv2
import numpy as np
import gradio as gr

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")
OUTPUTS_DIR = os.path.join(BASE_DIR, "outputs")

os.makedirs(OUTPUTS_DIR, exist_ok=True)


def get_dataset_images():
    """Return a sorted list of image paths inside the dataset folder."""
    if not os.path.isdir(DATASET_DIR):
        return []

    image_paths = []
    for filename in sorted(os.listdir(DATASET_DIR)):
        if filename.lower().endswith((".jpg", ".jpeg", ".png")):
            image_paths.append(os.path.join(DATASET_DIR, filename))
    return image_paths


def detect_document_boundary(image_bgr):
    """
    Detect the largest outer document boundary using basic OpenCV steps.
    Returns: (original, edges, morphological, final_boundary, message)
    """
    if image_bgr is None:
        return None, None, None, None, "Please provide a valid image."

    original = image_bgr.copy()
    image_area = original.shape[0] * original.shape[1]

    # Step 1: Convert to grayscale
    gray = cv2.cvtColor(original, cv2.COLOR_BGR2GRAY)

    # Step 2: Apply Gaussian Blur to reduce noise
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # Step 3: Detect edges using Canny Edge Detection
    edges = cv2.Canny(blurred, 50, 150)

    # Step 4: Apply morphological closing to remove small noise and connect gaps
    kernel = np.ones((5, 5), dtype=np.uint8)
    morph = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel)

    # Step 5: Find external contours
    contours, _ = cv2.findContours(morph, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if not contours:
        return original, edges, morph, original, "No contours found in this image."

    # Step 6: Find the largest contour as the document boundary
    largest_contour = max(contours, key=cv2.contourArea)
    largest_area = cv2.contourArea(largest_contour)

    # Check if the contour is large enough to be a real document (at least 5% of image)
    if largest_area < 0.05 * image_area:
        return original, edges, morph, original, "No suitable document boundary found."

    # Step 7: Draw the detected boundary on the original image
    final_boundary = original.copy()
    cv2.drawContours(final_boundary, [largest_contour], -1, (0, 255, 0), 6)

    return original, edges, morph, final_boundary, "Document boundary detected successfully."


def process_single_image(image_rgb):
    """Gradio callback for single-image boundary detection."""
    if image_rgb is None:
        return None, None, "Please upload or select a document image first."

    image_bgr = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)
    original, _, _, final_boundary, message = detect_document_boundary(image_bgr)

    original_rgb = cv2.cvtColor(original, cv2.COLOR_BGR2RGB)
    result_rgb = cv2.cvtColor(final_boundary, cv2.COLOR_BGR2RGB)
    return original_rgb, result_rgb, message


def save_four_outputs(folder_path, original, edges, morph, final_boundary):
    """Save the 4 required images for one document and verify all writes succeeded."""
    os.makedirs(folder_path, exist_ok=True)
    ok1 = cv2.imwrite(os.path.join(folder_path, "original.png"), original)
    ok2 = cv2.imwrite(os.path.join(folder_path, "edges.png"), edges)
    ok3 = cv2.imwrite(os.path.join(folder_path, "morphological.png"), morph)
    ok4 = cv2.imwrite(os.path.join(folder_path, "final_boundary.png"), final_boundary)
    return ok1 and ok2 and ok3 and ok4


def run_batch_paths(image_paths):
    """Process a list of image file paths and save 4 outputs per image."""
    if not image_paths:
        return [], "No images provided for batch processing."

    preview_gallery = []
    saved_count = 0

    for index, path in enumerate(image_paths, start=1):
        image_bgr = cv2.imread(path)
        if image_bgr is None:
            continue

        original, edges, morph, final_boundary, _ = detect_document_boundary(image_bgr)
        folder_path = os.path.join(OUTPUTS_DIR, f"image_{index}")

        if save_four_outputs(folder_path, original, edges, morph, final_boundary):
            saved_count += 1
            result_rgb = cv2.cvtColor(final_boundary, cv2.COLOR_BGR2RGB)
            preview_gallery.append((result_rgb, f"image_{index}"))

    total_files = saved_count * 4
    message = (
        f"Batch complete! Processed {saved_count} images and saved {total_files} output files "
        f"inside '{OUTPUTS_DIR}'."
    )
    return preview_gallery, message


def process_uploaded_batch(uploaded_files):
    """Batch process multiple images uploaded by the user."""
    if not uploaded_files:
        return [], "Please upload one or more document images."

    paths = [file.name for file in uploaded_files]
    return run_batch_paths(paths)


def process_sample_batch():
    """Batch process the first 10 images from the included dataset folder."""
    sample_paths = get_dataset_images()[:10]
    if len(sample_paths) < 10:
        return [], f"Expected at least 10 dataset images, found {len(sample_paths)}."

    return run_batch_paths(sample_paths)


def build_app():
    """Create the default Gradio interface."""
    sample_paths = get_dataset_images()

    with gr.Blocks(title="Document Boundary Detection Tool") as demo:
        gr.Markdown("# Document Boundary Detection Tool")
        gr.Markdown("Detect the outer boundary of documents using Python and OpenCV.")

        with gr.Tab("Single Image Detection"):
            with gr.Row():
                input_image = gr.Image(type="numpy", label="Upload Document Image")
                process_btn = gr.Button("Process Image", variant="primary")

            with gr.Row():
                original_out = gr.Image(label="Original Image")
                boundary_out = gr.Image(label="Detected Document Boundary")

            status_box = gr.Textbox(label="Status", interactive=False)

            if sample_paths:
                gr.Examples(
                    examples=[[path] for path in sample_paths],
                    inputs=[input_image],
                    label="Sample Document Images (Click any sample to load)",
                )

            process_btn.click(
                fn=process_single_image,
                inputs=[input_image],
                outputs=[original_out, boundary_out, status_box],
            )

        with gr.Tab("Batch Processing (10+ Images)"):
            gr.Markdown("Process multiple document images and save 4 outputs per image into `outputs/`.")

            with gr.Row():
                batch_upload = gr.File(
                    file_count="multiple",
                    file_types=["image"],
                    label="Upload Multiple Document Images",
                )

            with gr.Row():
                batch_upload_btn = gr.Button("Process Uploaded Batch", variant="primary")
                batch_sample_btn = gr.Button("Process 10 Sample Dataset Images", variant="secondary")

            batch_status = gr.Textbox(label="Batch Status", interactive=False)
            batch_gallery = gr.Gallery(label="Detected Boundaries", columns=5, height=400)

            batch_upload_btn.click(
                fn=process_uploaded_batch,
                inputs=[batch_upload],
                outputs=[batch_gallery, batch_status],
            )
            batch_sample_btn.click(
                fn=process_sample_batch,
                inputs=[],
                outputs=[batch_gallery, batch_status],
            )

    return demo


if __name__ == "__main__":
    app = build_app()
    app.launch()
