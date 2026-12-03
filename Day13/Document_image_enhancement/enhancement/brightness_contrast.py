import cv2


def adjust_brightness(image, brightness=0):
    """
    Adjust image brightness by adding a beta offset (-100 to +100).
    """
    if image is None:
        return None

    return cv2.convertScaleAbs(image, alpha=1.0, beta=brightness)


def adjust_contrast(image, contrast=1.0):
    """
    Adjust image contrast by multiplying pixel values by alpha (e.g. 0.5 to 2.5).
    """
    if image is None:
        return None

    return cv2.convertScaleAbs(image, alpha=contrast, beta=0)


def adjust_brightness_contrast(image, brightness=0, contrast=1.0):
    """
    Adjust both contrast (alpha) and brightness (beta) in one step:
    new_pixel = alpha * old_pixel + beta.
    """
    if image is None:
        return None

    adjusted = cv2.convertScaleAbs(image, alpha=contrast, beta=brightness)
    return adjusted
