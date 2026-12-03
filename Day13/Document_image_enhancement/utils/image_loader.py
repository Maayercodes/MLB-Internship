import os
import cv2


SUPPORTED_EXTENSIONS = (".jpg", ".jpeg", ".png", ".bmp", ".webp")


def list_sample_images(folder_path):
    """
    Return a sorted list of image filenames inside the given folder.
    """
    if not os.path.isdir(folder_path):
        return []

    files = []
    for name in sorted(os.listdir(folder_path)):
        if name.lower().endswith(SUPPORTED_EXTENSIONS):
            files.append(name)
    return files


def load_image_bgr(image_path):
    """
    Load an image from disk in OpenCV BGR format.
    Returns None if the file does not exist or cannot be read.
    """
    if not image_path or not os.path.isfile(image_path):
        return None

    image = cv2.imread(image_path)
    return image


def bgr_to_rgb(image):
    """
    Convert an OpenCV BGR (or grayscale) image to RGB for display.
    """
    if image is None:
        return None

    if len(image.shape) == 2:
        return cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)

    return cv2.cvtColor(image, cv2.COLOR_BGR2RGB)


def rgb_to_bgr(image):
    """
    Convert an RGB image (e.g., from Gradio upload) to OpenCV BGR format.
    """
    if image is None:
        return None

    if len(image.shape) == 2:
        return cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)

    return cv2.cvtColor(image, cv2.COLOR_RGB2BGR)


def get_image_dimensions(image):
    """
    Return a readable 'Width x Height px' string for an image.
    """
    if image is None:
        return "N/A"

    height, width = image.shape[:2]
    return f"{width} x {height} px"
