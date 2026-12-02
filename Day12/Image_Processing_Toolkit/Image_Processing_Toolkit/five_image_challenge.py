# Import required libraries for the five-image challenge
import os
from datetime import date
import cv2
import numpy as np

# Set paths to sample images and processed output folders
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAMPLE_DIR = os.path.join(BASE_DIR, "Sample_Images")
PROCESSED_DIR = os.path.join(BASE_DIR, "Processed_Images")


# Create a side-by-side BGR and RGB comparison image
def create_bgr_rgb_comparison(image_bgr):
    image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
    left = image_bgr.copy()
    right = image_rgb.copy()
    cv2.putText(left, "BGR (OpenCV)", (15, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
    cv2.putText(right, "RGB (Converted)", (15, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
    return np.hstack((left, right))


# Apply all required operations to one image and save to its output folder
def process_single_image(image_name):
    input_path = os.path.join(SAMPLE_DIR, image_name + ".jpg")
    output_folder = os.path.join(PROCESSED_DIR, image_name)

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    image = cv2.imread(input_path)
    if image is None:
        print("Error: Could not load", input_path)
        return 0

    height = image.shape[0]
    width = image.shape[1]
    saved_count = 0

    # 1. Grayscale conversion
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imwrite(os.path.join(output_folder, image_name + "_01_grayscale.jpg"), gray)
    saved_count = saved_count + 1

    # 2. Resizing
    resized = cv2.resize(image, (320, 240))
    cv2.imwrite(os.path.join(output_folder, image_name + "_02_resized_320x240.jpg"), resized)
    saved_count = saved_count + 1

    # 3. Cropping
    cropped = image[height // 4:(height * 3) // 4, width // 4:(width * 3) // 4]
    cv2.imwrite(os.path.join(output_folder, image_name + "_03_cropped.jpg"), cropped)
    saved_count = saved_count + 1

    # 4. Rotation by 90, 180, and 270 degrees
    rot_90 = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
    rot_180 = cv2.rotate(image, cv2.ROTATE_180)
    rot_270 = cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)
    cv2.imwrite(os.path.join(output_folder, image_name + "_04_rotate_90.jpg"), rot_90)
    cv2.imwrite(os.path.join(output_folder, image_name + "_05_rotate_180.jpg"), rot_180)
    cv2.imwrite(os.path.join(output_folder, image_name + "_06_rotate_270.jpg"), rot_270)
    saved_count = saved_count + 3

    # 5. Horizontal and vertical flipping
    flip_h = cv2.flip(image, 1)
    flip_v = cv2.flip(image, 0)
    cv2.imwrite(os.path.join(output_folder, image_name + "_07_flip_horizontal.jpg"), flip_h)
    cv2.imwrite(os.path.join(output_folder, image_name + "_08_flip_vertical.jpg"), flip_v)
    saved_count = saved_count + 2

    # 6. Rectangle drawing
    rect_img = image.copy()
    cv2.rectangle(rect_img, (width // 6, height // 6), ((width * 5) // 6, (height * 5) // 6), (0, 255, 0), 4)
    cv2.imwrite(os.path.join(output_folder, image_name + "_09_rectangle.jpg"), rect_img)
    saved_count = saved_count + 1

    # 7. Circle drawing
    circle_img = image.copy()
    cv2.circle(circle_img, (width // 2, height // 2), min(width, height) // 4, (255, 0, 0), 4)
    cv2.imwrite(os.path.join(output_folder, image_name + "_10_circle.jpg"), circle_img)
    saved_count = saved_count + 1

    # 8. Line drawing
    line_img = image.copy()
    cv2.line(line_img, (20, 20), (width - 20, height - 20), (0, 0, 255), 4)
    cv2.imwrite(os.path.join(output_folder, image_name + "_11_line.jpg"), line_img)
    saved_count = saved_count + 1

    # 9. Polygon drawing
    poly_img = image.copy()
    points = np.array(
        [[width // 2, height // 6], [(width * 5) // 6, (height * 3) // 4], [width // 6, (height * 3) // 4]],
        np.int32,
    )
    points = points.reshape((-1, 1, 2))
    cv2.polylines(poly_img, [points], True, (0, 255, 255), 4)
    cv2.imwrite(os.path.join(output_folder, image_name + "_12_polygon.jpg"), poly_img)
    saved_count = saved_count + 1

    # 10. Custom text and date addition
    text_img = image.copy()
    cv2.putText(text_img, image_name.upper(), (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 3)
    cv2.putText(text_img, "Date: " + str(date.today()), (30, 95), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
    cv2.imwrite(os.path.join(output_folder, image_name + "_13_custom_text.jpg"), text_img)
    saved_count = saved_count + 1

    # 11. Brightness adjustment
    bright_img = cv2.convertScaleAbs(image, alpha=1.0, beta=45)
    cv2.imwrite(os.path.join(output_folder, image_name + "_14_brightness.jpg"), bright_img)
    saved_count = saved_count + 1

    # 12. Contrast adjustment
    contrast_img = cv2.convertScaleAbs(image, alpha=1.6, beta=0)
    cv2.imwrite(os.path.join(output_folder, image_name + "_15_contrast.jpg"), contrast_img)
    saved_count = saved_count + 1

    # 13. BGR and RGB comparison
    bgr_rgb_img = create_bgr_rgb_comparison(image)
    cv2.imwrite(os.path.join(output_folder, image_name + "_16_bgr_rgb_comparison.jpg"), bgr_rgb_img)
    saved_count = saved_count + 1

    print("Processed", image_name + ":", saved_count, "images saved to", output_folder)
    return saved_count


# Run the challenge on all 5 sample images
def run_five_image_challenge():
    categories = ["landscape", "person", "vehicle", "document", "object"]
    total = 0
    for name in categories:
        total = total + process_single_image(name)
    print("\nFive-Image Challenge complete! Total images saved:", total)


if __name__ == "__main__":
    run_five_image_challenge()
