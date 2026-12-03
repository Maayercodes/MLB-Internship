import cv2
import numpy as np


def translate_image(image, shift_x=0, shift_y=0):
    """
    Move (translate) an image horizontally and vertically.
    Positive shift_x moves right; positive shift_y moves down.
    """
    if image is None:
        return None

    height, width = image.shape[:2]

    # Build the 2x3 translation matrix: [[1, 0, tx], [0, 1, ty]]
    translation_matrix = np.float32([
        [1, 0, shift_x],
        [0, 1, shift_y]
    ])

    # Apply the affine transformation to shift the image
    translated = cv2.warpAffine(image, translation_matrix, (width, height))
    return translated
