import cv2
import numpy as np


def order_points(points):
    """
    Arrange 4 corner points in consistent order:
    [top-left, top-right, bottom-right, bottom-left].
    """
    pts = np.array(points, dtype=np.float32).reshape(4, 2)
    ordered = np.zeros((4, 2), dtype=np.float32)

    # Top-left has the smallest (x + y) sum; bottom-right has the largest
    point_sums = pts.sum(axis=1)
    ordered[0] = pts[np.argmin(point_sums)]
    ordered[2] = pts[np.argmax(point_sums)]

    # Top-right has the smallest (y - x) diff; bottom-left has the largest
    point_diffs = np.diff(pts, axis=1)
    ordered[1] = pts[np.argmin(point_diffs)]
    ordered[3] = pts[np.argmax(point_diffs)]

    return ordered


def apply_perspective_transform(image, corners):
    """
    Warp a 4-corner document region into a flat, top-down rectangle.
    """
    if image is None or corners is None:
        return image

    rect = order_points(corners)
    top_left, top_right, bottom_right, bottom_left = rect

    # Compute the width of the new document image
    width_bottom = np.linalg.norm(bottom_right - bottom_left)
    width_top = np.linalg.norm(top_right - top_left)
    max_width = max(1, int(max(width_bottom, width_top)))

    # Compute the height of the new document image
    height_right = np.linalg.norm(top_right - bottom_right)
    height_left = np.linalg.norm(top_left - bottom_left)
    max_height = max(1, int(max(height_right, height_left)))

    # Destination corners for the flat top-down view
    dst_corners = np.float32([
        [0, 0],
        [max_width - 1, 0],
        [max_width - 1, max_height - 1],
        [0, max_height - 1]
    ])

    matrix = cv2.getPerspectiveTransform(rect, dst_corners)
    warped = cv2.warpPerspective(image, matrix, (max_width, max_height))
    return warped
