import cv2
import numpy as np


def sharpen_image(image):
    """
    Sharpen document text and edges using a simple 3x3 sharpening kernel.
    """
    if image is None:
        return None

    # Standard 3x3 sharpening kernel (center weight 5, neighbors -1)
    kernel = np.array([
        [0, -1, 0],
        [-1, 5, -1],
        [0, -1, 0]
    ], dtype=np.float32)

    sharpened = cv2.filter2D(image, -1, kernel)
    return sharpened
