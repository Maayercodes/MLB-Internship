import cv2


def convert_to_grayscale(image):
    """
    Convert a BGR color image to single-channel grayscale.
    If the image is already grayscale, return a copy of it.
    """
    if image is None:
        return None

    if len(image.shape) == 2:
        return image.copy()

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return gray
