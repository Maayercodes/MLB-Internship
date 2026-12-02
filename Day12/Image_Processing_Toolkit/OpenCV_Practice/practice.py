# Import required libraries for image processing and file paths
import os
from datetime import date
import cv2
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Set paths to sample images and practice output folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAMPLE_DIR = os.path.join(BASE_DIR, "Sample_Images")
OUTPUT_DIR = os.path.join(BASE_DIR, "OpenCV_Practice", "outputs")

if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

SAMPLE_IMAGE = os.path.join(SAMPLE_DIR, "landscape.jpg")


# 1. Reading and displaying images
def program_1_read_and_display(image_path):
    print("\n--- Program 1: Reading and Displaying Images ---")
    try:
        image = cv2.imread(image_path)
        if image is None:
            print("Error: Could not read image.")
            return None

        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        plt.figure(figsize=(6, 4))
        plt.imshow(image_rgb)
        plt.title("Original Image")
        plt.axis("off")
        out_path = os.path.join(OUTPUT_DIR, "01_display_image.png")
        plt.savefig(out_path)
        plt.close()
        print("Image read successfully and saved display preview to:", out_path)
        return image
    except Exception as error:
        print("Error in Program 1:", error)
        return None


# 2. Displaying image dimensions, channels, and file size
def program_2_image_properties(image_path):
    print("\n--- Program 2: Image Dimensions, Channels, and File Size ---")
    try:
        image = cv2.imread(image_path)
        if image is None:
            print("Error: Could not read image.")
            return

        height = image.shape[0]
        width = image.shape[1]
        if len(image.shape) == 3:
            channels = image.shape[2]
        else:
            channels = 1

        file_size_bytes = os.path.getsize(image_path)
        file_size_kb = round(file_size_bytes / 1024, 2)

        print("Width:", width, "pixels")
        print("Height:", height, "pixels")
        print("Channels:", channels)
        print("File size:", file_size_kb, "KB")
    except Exception as error:
        print("Error in Program 2:", error)


# 3. Converting BGR to RGB
def program_3_bgr_to_rgb(image_path):
    print("\n--- Program 3: Converting BGR to RGB ---")
    try:
        bgr_image = cv2.imread(image_path)
        if bgr_image is None:
            print("Error: Could not read image.")
            return

        rgb_image = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2RGB)
        out_path = os.path.join(OUTPUT_DIR, "03_rgb_image.jpg")
        cv2.imwrite(out_path, rgb_image)
        print("Converted BGR to RGB and saved to:", out_path)
    except Exception as error:
        print("Error in Program 3:", error)


# 4. Converting color images to grayscale
def program_4_grayscale(image_path):
    print("\n--- Program 4: Converting Color Image to Grayscale ---")
    try:
        image = cv2.imread(image_path)
        if image is None:
            print("Error: Could not read image.")
            return

        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        out_path = os.path.join(OUTPUT_DIR, "04_grayscale.jpg")
        cv2.imwrite(out_path, gray_image)
        print("Grayscale image shape:", gray_image.shape)
        print("Saved grayscale image to:", out_path)
    except Exception as error:
        print("Error in Program 4:", error)


# 5. Resizing images to different resolutions
def program_5_resize(image_path):
    print("\n--- Program 5: Resizing Images ---")
    try:
        image = cv2.imread(image_path)
        if image is None:
            print("Error: Could not read image.")
            return

        small_image = cv2.resize(image, (320, 240))
        large_image = cv2.resize(image, (800, 600))

        small_path = os.path.join(OUTPUT_DIR, "05_resized_320x240.jpg")
        large_path = os.path.join(OUTPUT_DIR, "05_resized_800x600.jpg")
        cv2.imwrite(small_path, small_image)
        cv2.imwrite(large_path, large_image)
        print("Saved 320x240 image to:", small_path)
        print("Saved 800x600 image to:", large_path)
    except Exception as error:
        print("Error in Program 5:", error)


# 6. Cropping different regions
def program_6_crop(image_path):
    print("\n--- Program 6: Cropping Image Regions ---")
    try:
        image = cv2.imread(image_path)
        if image is None:
            print("Error: Could not read image.")
            return

        height = image.shape[0]
        width = image.shape[1]

        top_left = image[0:height // 2, 0:width // 2]
        center_crop = image[height // 4:(height * 3) // 4, width // 4:(width * 3) // 4]

        cv2.imwrite(os.path.join(OUTPUT_DIR, "06_crop_top_left.jpg"), top_left)
        cv2.imwrite(os.path.join(OUTPUT_DIR, "06_crop_center.jpg"), center_crop)
        print("Saved top-left and center cropped images.")
    except Exception as error:
        print("Error in Program 6:", error)


# 7. Rotating images by 90, 180, and 270 degrees
def program_7_rotate(image_path):
    print("\n--- Program 7: Rotating Images (90, 180, 270) ---")
    try:
        image = cv2.imread(image_path)
        if image is None:
            print("Error: Could not read image.")
            return

        rot_90 = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
        rot_180 = cv2.rotate(image, cv2.ROTATE_180)
        rot_270 = cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)

        cv2.imwrite(os.path.join(OUTPUT_DIR, "07_rotate_90.jpg"), rot_90)
        cv2.imwrite(os.path.join(OUTPUT_DIR, "07_rotate_180.jpg"), rot_180)
        cv2.imwrite(os.path.join(OUTPUT_DIR, "07_rotate_270.jpg"), rot_270)
        print("Saved 90, 180, and 270 degree rotated images.")
    except Exception as error:
        print("Error in Program 7:", error)


# 8. Horizontal and vertical flipping
def program_8_flip(image_path):
    print("\n--- Program 8: Horizontal and Vertical Flipping ---")
    try:
        image = cv2.imread(image_path)
        if image is None:
            print("Error: Could not read image.")
            return

        flip_horizontal = cv2.flip(image, 1)
        flip_vertical = cv2.flip(image, 0)

        cv2.imwrite(os.path.join(OUTPUT_DIR, "08_flip_horizontal.jpg"), flip_horizontal)
        cv2.imwrite(os.path.join(OUTPUT_DIR, "08_flip_vertical.jpg"), flip_vertical)
        print("Saved horizontally and vertically flipped images.")
    except Exception as error:
        print("Error in Program 8:", error)


# 9. Drawing rectangles
def program_9_draw_rectangle(image_path):
    print("\n--- Program 9: Drawing Rectangles ---")
    try:
        image = cv2.imread(image_path)
        if image is None:
            print("Error: Could not read image.")
            return

        cv2.rectangle(image, (50, 50), (250, 200), (0, 255, 0), 3)
        out_path = os.path.join(OUTPUT_DIR, "09_rectangle.jpg")
        cv2.imwrite(out_path, image)
        print("Saved image with rectangle to:", out_path)
    except Exception as error:
        print("Error in Program 9:", error)


# 10. Drawing circles
def program_10_draw_circle(image_path):
    print("\n--- Program 10: Drawing Circles ---")
    try:
        image = cv2.imread(image_path)
        if image is None:
            print("Error: Could not read image.")
            return

        cv2.circle(image, (320, 240), 80, (255, 0, 0), 4)
        out_path = os.path.join(OUTPUT_DIR, "10_circle.jpg")
        cv2.imwrite(out_path, image)
        print("Saved image with circle to:", out_path)
    except Exception as error:
        print("Error in Program 10:", error)


# 11. Drawing lines
def program_11_draw_line(image_path):
    print("\n--- Program 11: Drawing Lines ---")
    try:
        image = cv2.imread(image_path)
        if image is None:
            print("Error: Could not read image.")
            return

        cv2.line(image, (50, 50), (590, 430), (0, 0, 255), 4)
        out_path = os.path.join(OUTPUT_DIR, "11_line.jpg")
        cv2.imwrite(out_path, image)
        print("Saved image with line to:", out_path)
    except Exception as error:
        print("Error in Program 11:", error)


# 12. Drawing polygons
def program_12_draw_polygon(image_path):
    print("\n--- Program 12: Drawing Polygons ---")
    try:
        image = cv2.imread(image_path)
        if image is None:
            print("Error: Could not read image.")
            return

        points = np.array([[200, 100], [450, 100], [500, 300], [150, 300]], np.int32)
        points = points.reshape((-1, 1, 2))
        cv2.polylines(image, [points], True, (0, 255, 255), 3)

        out_path = os.path.join(OUTPUT_DIR, "12_polygon.jpg")
        cv2.imwrite(out_path, image)
        print("Saved image with polygon to:", out_path)
    except Exception as error:
        print("Error in Program 12:", error)


# 13. Adding custom text and dates
def program_13_add_text_and_date(image_path):
    print("\n--- Program 13: Adding Custom Text and Dates ---")
    try:
        image = cv2.imread(image_path)
        if image is None:
            print("Error: Could not read image.")
            return

        today_text = "Date: " + str(date.today())
        cv2.putText(image, "OpenCV Practice", (40, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 3)
        cv2.putText(image, today_text, (40, 110), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)

        out_path = os.path.join(OUTPUT_DIR, "13_text_and_date.jpg")
        cv2.imwrite(out_path, image)
        print("Saved image with text and date to:", out_path)
    except Exception as error:
        print("Error in Program 13:", error)


# 14. Saving processed images
def program_14_save_image(image_path):
    print("\n--- Program 14: Saving Processed Images ---")
    try:
        image = cv2.imread(image_path)
        if image is None:
            print("Error: Could not read image.")
            return

        processed = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        out_path = os.path.join(OUTPUT_DIR, "14_saved_final.png")
        saved = cv2.imwrite(out_path, processed)
        if saved:
            print("Successfully saved processed image to:", out_path)
        else:
            print("Failed to save processed image.")
    except Exception as error:
        print("Error in Program 14:", error)


# Run all 14 practice programs on sample images
def run_all_practice_programs():
    sample_files = ["landscape.jpg", "person.jpg", "vehicle.jpg", "document.jpg", "object.jpg"]
    print("Checking all 5 sample images in Sample_Images/...")
    for filename in sample_files:
        full_path = os.path.join(SAMPLE_DIR, filename)
        img = cv2.imread(full_path)
        if img is not None:
            print("Verified sample image:", filename, "-> Shape:", img.shape)
        else:
            print("Warning: Could not load", filename)

    program_1_read_and_display(SAMPLE_IMAGE)
    program_2_image_properties(SAMPLE_IMAGE)
    program_3_bgr_to_rgb(SAMPLE_IMAGE)
    program_4_grayscale(SAMPLE_IMAGE)
    program_5_resize(SAMPLE_IMAGE)
    program_6_crop(SAMPLE_IMAGE)
    program_7_rotate(SAMPLE_IMAGE)
    program_8_flip(SAMPLE_IMAGE)
    program_9_draw_rectangle(SAMPLE_IMAGE)
    program_10_draw_circle(SAMPLE_IMAGE)
    program_11_draw_line(SAMPLE_IMAGE)
    program_12_draw_polygon(SAMPLE_IMAGE)
    program_13_add_text_and_date(SAMPLE_IMAGE)
    program_14_save_image(SAMPLE_IMAGE)
    print("\nAll 14 OpenCV practice programs completed!")


if __name__ == "__main__":
    run_all_practice_programs()
