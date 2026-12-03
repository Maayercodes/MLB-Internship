import cv2


def apply_gaussian_blur(image, kernel_size=5):
    """
    Smooth an image using Gaussian Blur to reduce general camera noise.
    """
    if image is None:
        return None

    # Ensure kernel_size is an odd positive integer
    if kernel_size % 2 == 0:
        kernel_size += 1
    kernel_size = max(1, kernel_size)

    return cv2.GaussianBlur(image, (kernel_size, kernel_size), 0)


def apply_median_blur(image, kernel_size=5):
    """
    Smooth an image using Median Blur, effective for salt-and-pepper noise.
    """
    if image is None:
        return None

    if kernel_size % 2 == 0:
        kernel_size += 1
    kernel_size = max(3, kernel_size)

    return cv2.medianBlur(image, kernel_size)


def apply_bilateral_filter(image, diameter=9, sigma_color=75, sigma_space=75):
    """
    Reduce noise while keeping text edges sharp using Bilateral Filtering.
    """
    if image is None:
        return None

    return cv2.bilateralFilter(image, diameter, sigma_color, sigma_space)


def denoise_image(image, method="Bilateral"):
    """
    Apply the chosen denoising method to the image.
    Supported methods: 'None', 'Gaussian', 'Median', 'Bilateral'.
    """
    if image is None:
        return None

    if method == "Gaussian":
        return apply_gaussian_blur(image, kernel_size=3)
    elif method == "Median":
        return apply_median_blur(image, kernel_size=3)
    elif method == "Bilateral":
        return apply_bilateral_filter(image, diameter=7, sigma_color=50, sigma_space=50)
    else:
        return image.copy()
