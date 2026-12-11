"""
Configuration file for the Smart Parking Lot Occupancy Analyzer.
All paths, model settings, and thresholds are stored here so they are easy to adjust.
"""

from pathlib import Path

# ---------------------------------------------------------------------------
# Project Paths
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
INPUT_DIR = DATA_DIR / "input"
NEW_TEST_DIR = DATA_DIR / "new_test"
SLOTS_FILE = DATA_DIR / "slots.json"
REFERENCE_IMAGE_PATH = INPUT_DIR / "2012-12-07_19_57_28.jpg"
OUTPUT_DIR = BASE_DIR / "outputs"

# ---------------------------------------------------------------------------
# ORB + RANSAC Slot Alignment
# ---------------------------------------------------------------------------
ORB_NFEATURES = 5000
ORB_RATIO_TEST = 0.75
ORB_MIN_GOOD_MATCHES = 15
ORB_MIN_INLIERS = 10
ORB_MIN_SHIFT_PX = 10.0

# ---------------------------------------------------------------------------
# Image Preprocessing & Edge Detection
# ---------------------------------------------------------------------------
CLAHE_CLIP_LIMIT = 2.0
CLAHE_TILE_GRID_SIZE = (8, 8)
GAUSSIAN_KERNEL_SIZE = (9, 9)
CANNY_LOW_THRESHOLD = 90
CANNY_HIGH_THRESHOLD = 210
MORPH_KERNEL_SIZE = (3, 3)

# ---------------------------------------------------------------------------
# YOLO Object Detection (CPU, Pretrained, No Training)
# ---------------------------------------------------------------------------
YOLO_MODEL_PATH = "yolo26s.pt"
YOLO_DEVICE = "cpu"
YOLO_IMAGE_SIZE = 1280
YOLO_CONFIDENCE = 0.15

# COCO vehicle class IDs: 2=car, 3=motorcycle, 5=bus, 7=truck
VEHICLE_CLASS_IDS = [2, 3, 5, 7]

# ---------------------------------------------------------------------------
# Slot Occupancy Analysis (Geometric + Fallback Edge/Contour Thresholds)
# ---------------------------------------------------------------------------
# Erode the slot mask slightly so neighboring cars/lines do not leak into the slot
SLOT_ERODE_KERNEL_SIZE = (7, 7)
SLOT_ERODE_ITERATIONS = 1

# Fallback thresholds used when YOLO does not detect a vehicle center inside a slot
DEFAULT_METHOD = "combined"
EDGE_DENSITY_THRESHOLD = 0.15
MIN_CONTOUR_AREA = 80
CONTOUR_AREA_RATIO_THRESHOLD = 0.17

# ---------------------------------------------------------------------------
# Evaluation Split (5 images for optional tuning, 10 held-out test images)
# ---------------------------------------------------------------------------
TUNING_IMAGE_COUNT = 5

# ---------------------------------------------------------------------------
# Visualization Colors (BGR format for OpenCV)
# ---------------------------------------------------------------------------
COLOR_OCCUPIED = (0, 0, 255)   # Red
COLOR_VACANT = (0, 255, 0)     # Green
COLOR_VEHICLE = (255, 200, 0)  # Cyan-blue for YOLO boxes
