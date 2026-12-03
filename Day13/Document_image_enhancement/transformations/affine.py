import cv2
import numpy as np


def apply_affine_transform(image, src_points=None, dst_points=None):
    """
    Apply a 3-point affine transformation (preserves parallel lines).
    If no points are given, applies a subtle default skew for demonstration.
    """
    if image is None:
        return None

    height, width = image.shape[:2]

    if src_points is None:
        src_points = np.float32([
            [0, 0],
            [width - 1, 0],
            [0, height - 1]
        ])
    else:
        src_points = np.float32(src_points)

    if dst_points is None:
        dst_points = np.float32([
            [int(width * 0.05), int(height * 0.05)],
            [int(width * 0.92), int(height * 0.02)],
            [int(width * 0.08), int(height * 0.95)]
        ])
    else:
        dst_points = np.float32(dst_points)

    affine_matrix = cv2.getAffineTransform(src_points, dst_points)
    transformed = cv2.warpAffine(image, affine_matrix, (width, height))
    return transformed
