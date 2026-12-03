import cv2


def rotate_image(image, angle=0.0, scale=1.0):
    """
    Rotate an image around its center by the given angle (in degrees).
    Positive angles rotate counter-clockwise.
    """
    if image is None:
        return None

    height, width = image.shape[:2]
    center = (width // 2, height // 2)

    # Calculate the 2x3 rotation matrix
    rotation_matrix = cv2.getRotationMatrix2D(center, angle, scale)

    # Rotate the image using warpAffine
    rotated = cv2.warpAffine(image, rotation_matrix, (width, height))
    return rotated
