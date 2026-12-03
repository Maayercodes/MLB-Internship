from transformations.perspective import apply_perspective_transform
from enhancement.grayscale import convert_to_grayscale
from enhancement.denoising import denoise_image
from enhancement.brightness_contrast import adjust_brightness_contrast
from enhancement.sharpening import sharpen_image
from utils.document_detector import detect_document_corners


def process_document(
    image_bgr,
    enable_perspective=True,
    enable_grayscale=True,
    denoise_method="Bilateral",
    brightness=10,
    contrast=1.15,
    enable_sharpening=True,
):
    """
    Run the complete Document Image Enhancement pipeline on a BGR image.

    Returns a dictionary containing:
        - original: Original BGR image (unchanged)
        - perspective_corrected: Image after perspective correction (or original)
        - enhanced: Final enhanced image
        - perspective_applied: Boolean indicating if perspective warp ran
        - status_message: Summary of the steps applied
    """
    if image_bgr is None:
        return None

    original = image_bgr.copy()
    status_notes = []

    # Step 1: Perspective correction (if enabled and corners are detected)
    if enable_perspective:
        corners, detected, detect_msg = detect_document_corners(original)
        if detected and corners is not None:
            perspective_img = apply_perspective_transform(original, corners)
            perspective_applied = True
        else:
            perspective_img = original.copy()
            perspective_applied = False
        status_notes.append(detect_msg)
    else:
        perspective_img = original.copy()
        perspective_applied = False
        status_notes.append("Perspective correction disabled.")

    current = perspective_img.copy()

    # Step 2: Grayscale conversion
    if enable_grayscale:
        current = convert_to_grayscale(current)
        status_notes.append("Grayscale: On")
    else:
        status_notes.append("Grayscale: Off")

    # Step 3: Noise reduction
    if denoise_method and denoise_method != "None":
        current = denoise_image(current, method=denoise_method)
    status_notes.append(f"Denoise: {denoise_method}")

    # Step 4: Brightness & Contrast adjustment
    current = adjust_brightness_contrast(current, brightness=brightness, contrast=contrast)
    status_notes.append(f"Brightness: {brightness:+d}, Contrast: {contrast:.2f}x")

    # Step 5: Sharpening
    if enable_sharpening:
        current = sharpen_image(current)
        status_notes.append("Sharpening: On")
    else:
        status_notes.append("Sharpening: Off")

    return {
        "original": original,
        "perspective_corrected": perspective_img,
        "enhanced": current,
        "perspective_applied": perspective_applied,
        "status_message": " | ".join(status_notes),
    }
