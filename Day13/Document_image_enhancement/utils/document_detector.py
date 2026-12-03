import cv2
import numpy as np


def is_already_upright_inner_border(approx, gray_image):
    """
    Check if a 4-point contour is just an upright printed border on a flat white page.
    """
    pts = approx.reshape(4, 2)
    x_coords = pts[:, 0]
    y_coords = pts[:, 1]

    # Sort points roughly into top/bottom and left/right to check tilt
    top_y = sorted(y_coords)[:2]
    bottom_y = sorted(y_coords)[2:]
    left_x = sorted(x_coords)[:2]
    right_x = sorted(x_coords)[2:]

    is_straight = (
        abs(int(top_y[0]) - int(top_y[1])) <= 8
        and abs(int(bottom_y[0]) - int(bottom_y[1])) <= 8
        and abs(int(left_x[0]) - int(left_x[1])) <= 8
        and abs(int(right_x[0]) - int(right_x[1])) <= 8
    )

    if not is_straight:
        return False

    # Check if the outer margin around the image is bright white paper
    top_margin_mean = float(np.mean(gray_image[:15, :]))
    return top_margin_mean > 180


def detect_document_corners(image):
    """
    Detect the 4 outer corners of a document in an image using contours.

    Returns:
        (corners, detected, message)
        - corners: 4x2 numpy array of (x, y) points in original image scale, or None.
        - detected: True if a tilted/framed document was confidently found.
        - message: Short human-readable explanation of the detection result.
    """
    if image is None:
        return None, False, "No image provided."

    orig_height, orig_width = image.shape[:2]

    # Resize down to a fixed height for fast and consistent edge detection
    target_height = 500.0
    ratio = orig_height / target_height
    resized_width = max(1, int(orig_width / ratio))
    resized = cv2.resize(image, (resized_width, int(target_height)))
    resized_area = resized_width * int(target_height)

    # Convert to grayscale and smooth out minor texture noise
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # Detect edges and dilate slightly so broken border lines connect
    edges = cv2.Canny(blurred, 50, 150)
    kernel = np.ones((3, 3), dtype=np.uint8)
    edges = cv2.dilate(edges, kernel, iterations=1)

    # Use RETR_EXTERNAL so inner printed boxes are not chosen over outer edges
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contours = sorted(contours, key=cv2.contourArea, reverse=True)[:5]

    for contour in contours:
        area = cv2.contourArea(contour)
        area_ratio = area / resized_area

        # Ignore tiny contours (noise or small text boxes)
        if area_ratio < 0.15:
            continue

        perimeter = cv2.arcLength(contour, True)
        approx = cv2.approxPolyDP(contour, 0.02 * perimeter, True)

        if len(approx) == 4 and cv2.isContourConvex(approx):
            # If the contour covers almost the entire image, it is already flat
            if area_ratio > 0.95:
                return None, False, "Document already fills frame (no perspective warp needed)."

            # Ignore upright printed borders on flat white pages
            if is_already_upright_inner_border(approx, gray):
                return None, False, "Document is already aligned (inner border ignored)."

            # Scale the 4 corner points back to the original image size
            corners = approx.reshape(4, 2).astype(np.float32) * ratio
            return corners, True, "Tilted document detected (4 corners found)."

    # Safe fallback when no confident 4-corner document boundary is found
    return None, False, "No tilted document border detected; keeping original framing."
