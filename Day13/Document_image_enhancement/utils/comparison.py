import cv2
import numpy as np


def ensure_bgr(image):
    """Ensure an image has 3 BGR channels so images can be stacked side-by-side."""
    if len(image.shape) == 2:
        return cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
    return image


def create_before_after_comparison(
    original_bgr,
    enhanced_img,
    left_label="Original",
    right_label="Final Enhanced",
):
    """
    Create a clean side-by-side comparison image with labels at the top.
    """
    if original_bgr is None or enhanced_img is None:
        return None

    left = ensure_bgr(original_bgr.copy())
    right = ensure_bgr(enhanced_img.copy())

    # Match the height of the right image to the left image
    target_h = left.shape[0]
    right_h, right_w = right.shape[:2]
    if right_h != target_h:
        new_w = max(1, int(right_w * (target_h / right_h)))
        right = cv2.resize(right, (new_w, target_h), interpolation=cv2.INTER_AREA)

    # Add a thin vertical divider between before and after
    divider = np.full((target_h, 8, 3), 226, dtype=np.uint8)
    combined = np.hstack([left, divider, right])

    # Add a clean header bar above the images for labels
    banner_h = 56
    total_w = combined.shape[1]
    banner = np.full((banner_h, total_w, 3), 248, dtype=np.uint8)

    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(banner, left_label, (20, 38), font, 0.9, (30, 41, 59), 2, cv2.LINE_AA)
    right_x = left.shape[1] + divider.shape[1] + 20
    cv2.putText(banner, right_label, (right_x, 38), font, 0.9, (30, 58, 138), 2, cv2.LINE_AA)

    comparison = np.vstack([banner, combined])
    return comparison
