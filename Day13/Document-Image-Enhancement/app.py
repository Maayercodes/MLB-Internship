import os
import cv2
import numpy as np
import gradio as gr

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")
OUTPUTS_DIR = os.path.join(BASE_DIR, "outputs")

os.makedirs(OUTPUTS_DIR, exist_ok=True)


def get_dataset_images():
    """Return a sorted list of sample image paths from the dataset folder."""
    if not os.path.isdir(DATASET_DIR):
        return []

    paths = []
    for filename in sorted(os.listdir(DATASET_DIR)):
        if filename.lower().endswith((".jpg", ".jpeg", ".png")):
            paths.append(os.path.join(DATASET_DIR, filename))
    return paths


def order_points(points):
    """Order 4 corner points as: top-left, top-right, bottom-right, bottom-left."""
    pts = points.reshape(4, 2).astype(np.float32)
    ordered = np.zeros((4, 2), dtype=np.float32)

    point_sums = pts.sum(axis=1)
    ordered[0] = pts[np.argmin(point_sums)]
    ordered[2] = pts[np.argmax(point_sums)]

    point_diffs = np.diff(pts, axis=1)
    ordered[1] = pts[np.argmin(point_diffs)]
    ordered[3] = pts[np.argmax(point_diffs)]

    return ordered


def correct_perspective(image_bgr):
    """Detect 4 document corners and apply perspective correction with safe fallback."""
    image_area = image_bgr.shape[0] * image_bgr.shape[1]

    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, 50, 150)

    kernel = np.ones((3, 3), dtype=np.uint8)
    edges = cv2.dilate(edges, kernel, iterations=1)

    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contours = sorted(contours, key=cv2.contourArea, reverse=True)[:5]

    for contour in contours:
        area_ratio = cv2.contourArea(contour) / image_area
        if area_ratio < 0.15 or area_ratio > 0.95:
            continue

        perimeter = cv2.arcLength(contour, True)
        approx = cv2.approxPolyDP(contour, 0.02 * perimeter, True)

        if len(approx) == 4 and cv2.isContourConvex(approx):
            rect = order_points(approx)
            top_left, top_right, bottom_right, bottom_left = rect

            width_a = np.linalg.norm(bottom_right - bottom_left)
            width_b = np.linalg.norm(top_right - top_left)
            max_width = max(1, int(max(width_a, width_b)))

            height_a = np.linalg.norm(top_right - bottom_right)
            height_b = np.linalg.norm(top_left - bottom_left)
            max_height = max(1, int(max(height_a, height_b)))

            dst_points = np.float32([
                [0, 0],
                [max_width - 1, 0],
                [max_width - 1, max_height - 1],
                [0, max_height - 1],
            ])

            matrix = cv2.getPerspectiveTransform(rect, dst_points)
            warped = cv2.warpPerspective(image_bgr, matrix, (max_width, max_height))
            return warped, "Perspective corrected (4 corners detected)."

    return image_bgr.copy(), "No 4-corner document boundary found; used original image."


def enhance_document(image_bgr):
    """Run perspective correction, grayscale, denoising, brightness/contrast, and sharpening."""
    if image_bgr is None:
        return None, None, None, "Please provide a valid image."

    original = image_bgr.copy()

    # Step 1: Perspective correction
    corrected, persp_msg = correct_perspective(original)

    # Step 2: Convert to grayscale
    gray = cv2.cvtColor(corrected, cv2.COLOR_BGR2GRAY)

    # Step 3: Reduce noise while keeping text edges sharp
    denoised = cv2.bilateralFilter(gray, 7, 50, 50)

    # Step 4: Improve brightness (beta=12) and contrast (alpha=1.2)
    bright_contrast = cv2.convertScaleAbs(denoised, alpha=1.2, beta=12)

    # Step 5: Sharpen using a basic 3x3 kernel
    sharpen_kernel = np.array([
        [0, -1, 0],
        [-1, 5, -1],
        [0, -1, 0],
    ], dtype=np.float32)
    enhanced = cv2.filter2D(bright_contrast, -1, sharpen_kernel)

    status = f"{persp_msg} Enhancement complete."
    return original, corrected, enhanced, status


def process_single_image(image_rgb):
    """Gradio callback for single-image document enhancement."""
    if image_rgb is None:
        return None, None, None, "Please upload or select a document image first."

    image_bgr = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)
    original, corrected, enhanced, status = enhance_document(image_bgr)

    original_rgb = cv2.cvtColor(original, cv2.COLOR_BGR2RGB)
    corrected_rgb = cv2.cvtColor(corrected, cv2.COLOR_BGR2RGB)
    enhanced_rgb = cv2.cvtColor(enhanced, cv2.COLOR_GRAY2RGB)
    return original_rgb, corrected_rgb, enhanced_rgb, status


def save_three_outputs(folder_path, original, corrected, enhanced):
    """Save original, perspective_corrected, and enhanced images into folder_path."""
    os.makedirs(folder_path, exist_ok=True)
    ok1 = cv2.imwrite(os.path.join(folder_path, "original.png"), original)
    ok2 = cv2.imwrite(os.path.join(folder_path, "perspective_corrected.png"), corrected)
    ok3 = cv2.imwrite(os.path.join(folder_path, "enhanced.png"), enhanced)
    return ok1 and ok2 and ok3


def run_batch_paths(image_paths):
    """Process a list of image paths and save 3 outputs per image."""
    if not image_paths:
        return [], "No images selected for batch processing."

    gallery_items = []
    saved_count = 0

    for index, path in enumerate(image_paths, start=1):
        image_bgr = cv2.imread(path)
        if image_bgr is None:
            continue

        original, corrected, enhanced, _ = enhance_document(image_bgr)
        folder_path = os.path.join(OUTPUTS_DIR, f"image_{index}")

        if save_three_outputs(folder_path, original, corrected, enhanced):
            saved_count += 1
            gallery_items.append((cv2.cvtColor(original, cv2.COLOR_BGR2RGB), f"image_{index}: Original"))
            gallery_items.append((cv2.cvtColor(corrected, cv2.COLOR_BGR2RGB), f"image_{index}: Perspective Corrected"))
            gallery_items.append((cv2.cvtColor(enhanced, cv2.COLOR_GRAY2RGB), f"image_{index}: Final Enhanced"))

    total_files = saved_count * 3
    message = (
        f"Batch complete! Processed {saved_count} images and saved {total_files} output files "
        f"in '{OUTPUTS_DIR}'."
    )
    return gallery_items, message


def process_uploaded_batch(uploaded_files):
    """Process multiple uploaded tilted document images."""
    if not uploaded_files:
        return [], "Please upload one or more tilted document images."

    paths = [file.name for file in uploaded_files]
    return run_batch_paths(paths)


def process_tilted_samples_batch():
    """Process the first 5 included tilted sample images together."""
    sample_paths = get_dataset_images()[:5]
    if len(sample_paths) < 5:
        return [], f"Expected at least 5 sample images, found {len(sample_paths)}."

    return run_batch_paths(sample_paths)


def build_app():
    """Build the default Gradio interface."""
    sample_paths = get_dataset_images()

    with gr.Blocks(title="Document Image Enhancement Tool") as demo:
        gr.Markdown("# Document Image Enhancement Tool")
        gr.Markdown("Straighten tilted documents and improve readability using Python and OpenCV.")

        with gr.Tab("Single Image Enhancement"):
            with gr.Row():
                input_image = gr.Image(type="numpy", label="Upload Document Image")
                process_btn = gr.Button("Process Image", variant="primary")

            with gr.Row():
                original_out = gr.Image(label="Original Image")
                corrected_out = gr.Image(label="Perspective Corrected Image")
                enhanced_out = gr.Image(label="Final Enhanced Image")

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
                outputs=[original_out, corrected_out, enhanced_out, status_box],
            )

        with gr.Tab("Batch Processing (5 Tilted Documents Challenge)"):
            gr.Markdown(
                "Process multiple tilted documents and save `original.png`, "
                "`perspective_corrected.png`, and `enhanced.png` for each image."
            )

            batch_upload = gr.File(
                file_count="multiple",
                file_types=["image"],
                label="Upload Multiple Tilted Document Images",
            )

            with gr.Row():
                batch_upload_btn = gr.Button("Process Uploaded Images", variant="primary")
                batch_sample_btn = gr.Button("Process 5 Tilted Sample Images", variant="secondary")

            batch_status = gr.Textbox(label="Batch Status", interactive=False)
            comparison_gallery = gr.Gallery(
                label="Before and After Comparison (Original / Perspective Corrected / Enhanced)",
                columns=3,
                height=500,
            )

            batch_upload_btn.click(
                fn=process_uploaded_batch,
                inputs=[batch_upload],
                outputs=[comparison_gallery, batch_status],
            )
            batch_sample_btn.click(
                fn=process_tilted_samples_batch,
                inputs=[],
                outputs=[comparison_gallery, batch_status],
            )

    return demo


if __name__ == "__main__":
    app = build_app()
    app.launch()
