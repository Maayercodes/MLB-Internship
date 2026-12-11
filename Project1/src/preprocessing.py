"""
Image preprocessing and edge/morphology extraction module.

Pipeline:
  1. Grayscale conversion
  2. CLAHE (Contrast Limited Adaptive Histogram Equalization)
  3. Gaussian blur
  4. Canny edge detection
  5. Morphological closing
"""

from pathlib import Path

import cv2
import numpy as np

import config


def preprocess_image(image):
    """Run grayscale, CLAHE, Gaussian blur, Canny, and morphological closing.

    Args:
        image: Input BGR image (NumPy array).

    Returns:
        dict with intermediate and final results:
          - "gray": grayscale image
          - "clahe": contrast-enhanced grayscale image
          - "blurred": smoothed image
          - "edges": raw Canny edge map (0 or 255)
          - "closed": morphologically closed edge map (0 or 255)
    """
    # 1. Convert color image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 2. Enhance local contrast using CLAHE (helps with shadows and lighting)
    clahe = cv2.createCLAHE(
        clipLimit=config.CLAHE_CLIP_LIMIT,
        tileGridSize=config.CLAHE_TILE_GRID_SIZE,
    )
    enhanced = clahe.apply(gray)

    # 3. Smooth out small noise before finding edges
    blurred = cv2.GaussianBlur(enhanced, config.GAUSSIAN_KERNEL_SIZE, 0)

    # 4. Detect edges with Canny
    edges = cv2.Canny(
        blurred,
        config.CANNY_LOW_THRESHOLD,
        config.CANNY_HIGH_THRESHOLD,
    )

    # 5. Connect small gaps in edges using morphological closing
    kernel = np.ones(config.MORPH_KERNEL_SIZE, dtype=np.uint8)
    closed = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel)

    return {
        "gray": gray,
        "clahe": enhanced,
        "blurred": blurred,
        "edges": edges,
        "closed": closed,
    }


def save_preprocessing_outputs(results, stem, output_dir=config.OUTPUT_DIR):
    """Save Canny edge and morphological closing images to outputs/."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    edges_path = output_dir / f"{stem}_edges.jpg"
    morph_path = output_dir / f"{stem}_morph.jpg"

    cv2.imwrite(str(edges_path), results["edges"])
    cv2.imwrite(str(morph_path), results["closed"])
    return edges_path, morph_path


if __name__ == "__main__":
    sample_images = sorted(config.INPUT_DIR.glob("*.jpg"))
    if not sample_images:
        raise FileNotFoundError(f"No .jpg images found in {config.INPUT_DIR}")

    sample_path = sample_images[0]
    img = cv2.imread(str(sample_path))
    if img is None:
        raise FileNotFoundError(f"Could not read {sample_path}")

    res = preprocess_image(img)
    edges_path, morph_path = save_preprocessing_outputs(res, sample_path.stem)

    edge_pixels = int(np.count_nonzero(res["edges"]))
    closed_pixels = int(np.count_nonzero(res["closed"]))
    print(f"Processed: {sample_path.name} (shape: {img.shape})")
    print(f"Edge pixels (Canny): {edge_pixels} | After morph closing: {closed_pixels}")
    print(f"Saved: {edges_path}")
    print(f"Saved: {morph_path}")
