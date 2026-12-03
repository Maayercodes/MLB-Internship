import cv2


def scale_image(image, scale_factor=1.0):
    """
    Resize an image by a given scale factor.
    Uses INTER_AREA when shrinking and INTER_CUBIC when enlarging.
    """
    if image is None:
        return None

    if scale_factor <= 0:
        return image.copy()

    height, width = image.shape[:2]
    new_width = max(1, int(width * scale_factor))
    new_height = max(1, int(height * scale_factor))

    if scale_factor < 1.0:
        interpolation = cv2.INTER_AREA
    else:
        interpolation = cv2.INTER_CUBIC

    resized = cv2.resize(image, (new_width, new_height), interpolation=interpolation)
    return resized
