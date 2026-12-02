# Day 12 – OpenCV Fundamentals & Image Processing Toolkit

## Project Overview

This project focuses on learning OpenCV fundamentals and implementing basic image processing techniques using Python.

As part of this project, I practiced different OpenCV operations and developed an interactive **Image Processing Toolkit** using Gradio. The toolkit allows users to upload images, apply different processing operations, preview results, and download processed images.

The project also includes a Five-Image Challenge in which multiple image processing operations were applied to five different types of images.

## Technologies Used

- Python
- OpenCV (`cv2`)
- NumPy
- Matplotlib
- Gradio

## Tasks Completed

### 1. OpenCV Practice Programs

Implemented 14 beginner-friendly practice programs:

1. Reading and displaying images.
2. Checking image properties such as width, height, channels, and file size.
3. Converting BGR images to RGB.
4. Converting color images to grayscale.
5. Resizing images.
6. Cropping images using NumPy slicing.
7. Rotating images by 90°, 180°, and 270°.
8. Flipping images horizontally and vertically.
9. Drawing rectangles on images.
10. Drawing circles on images.
11. Drawing lines on images.
12. Drawing polygons on images.
13. Adding custom text and dates to images.
14. Saving processed images using OpenCV.

### 2. Image Processing Toolkit

Developed an interactive image processing application using Gradio.

**Implemented Features:**

- Upload and preview images.
- Convert images to grayscale.
- Resize images using custom width and height.
- Crop images using coordinates.
- Rotate images.
- Flip images horizontally and vertically.
- Draw rectangles, circles, lines, and polygons.
- Add custom text and dates.
- Adjust image brightness.
- Adjust image contrast.
- Compare BGR and RGB color representations.
- Display original and processed images side by side.
- Save and download processed images.

### 3. Five-Image Challenge

Applied image processing operations to five different image categories:

- Landscape
- Person
- Vehicle
- Document
- Object

A total of 16 processed outputs were generated for each image category.

**Total Processed Images: 80**

All generated images were organized into separate category folders inside `Processed_Images/`.

## Important Concepts Learned

### 1. Difference Between BGR and RGB

BGR and RGB are two different ways of representing color information in an image.

- **BGR:** Blue, Green, Red.
- **RGB:** Red, Green, Blue.

OpenCV reads color images in BGR format by default, whereas Matplotlib and Gradio use RGB format for displaying images.

If a BGR image is displayed without conversion, its colors may appear incorrect.

To convert BGR into RGB, I used:

```python
rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
```

This conversion ensures that images display with their correct colors.

### 2. What Are Grayscale Images?

A grayscale image contains different shades of gray instead of separate red, green, and blue color channels.

Each pixel represents a brightness value, generally ranging from 0 to 255:

- 0 represents black.
- 255 represents white.
- Values between 0 and 255 represent different shades of gray.

I used the following OpenCV function:

```python
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
```

**Why Grayscale Is Used:**

- Reduces image data from three color channels to one.
- Makes images simpler to process.
- Can reduce computational requirements.
- Is useful for tasks such as edge detection, thresholding, and image analysis.

### 3. OpenCV Functions Used

| OpenCV Function | Purpose |
|---|---|
| `cv2.imread()` | Reads an image from a file. |
| `cv2.imwrite()` | Saves an image to disk. |
| `cv2.cvtColor()` | Converts image color formats. |
| `cv2.resize()` | Changes image dimensions. |
| `cv2.rotate()` | Rotates an image. |
| `cv2.flip()` | Flips an image. |
| `cv2.rectangle()` | Draws rectangles. |
| `cv2.circle()` | Draws circles. |
| `cv2.line()` | Draws lines. |
| `cv2.polylines()` | Draws polygons and connected lines. |
| `cv2.putText()` | Adds text to an image. |
| `cv2.convertScaleAbs()` | Adjusts brightness and contrast. |

**Additional Libraries:**

- NumPy: Used for image arrays, cropping, and combining images.
- Matplotlib: Used for displaying image previews during practice.
- Gradio: Used to build the interactive web interface.

## Challenges Faced and Solutions

### 1. BGR vs RGB Color Differences

**Challenge:** Images displayed with incorrect colors when using OpenCV with image visualization tools.

**Solution:** Converted BGR images into RGB using `cv2.cvtColor()` before displaying them.

### 2. Image Upload Validation

**Challenge:** Handling missing uploads and invalid image files without crashing the application.

**Solution:** Added image validation using file checks and `cv2.imread()`. Used `try/except` blocks to handle unexpected errors and display understandable messages.

### 3. Image Cropping Coordinates

**Challenge:** Incorrect cropping coordinates could produce empty images or invalid results.

**Solution:** Added coordinate validation to ensure that cropping boundaries remain within the original image dimensions.

### 4. Displaying Original and Processed Images

**Challenge:** Comparing images with different dimensions could make side-by-side visualization difficult.

**Solution:** Used image resizing and NumPy's `np.hstack()` to display both images together.

### 5. Processing Multiple Image Categories

**Challenge:** Applying the same processing operations to different types of images while keeping the outputs organized.

**Solution:** Created a separate Five-Image Challenge script and organized all processed images into category-specific folders.

### 6. Handling Unexpected Inputs

**Challenge:** Invalid values, such as text entered into numeric fields, could interrupt image processing.

**Solution:** Implemented input validation and exception handling to prevent application crashes and avoid exposing Python tracebacks in the interface.

## Project Structure

```text
Day-12/
│
├── Image_Processing_Toolkit/
│   ├── app.py
│   └── five_image_challenge.py
│
├── OpenCV_Practice/
│   ├── practice.py
│   └── outputs/
│
├── Sample_Images/
│   ├── landscape.jpg
│   ├── person.jpg
│   ├── vehicle.jpg
│   ├── document.jpg
│   └── object.jpg
│
├── Processed_Images/
│   ├── landscape/
│   ├── person/
│   ├── vehicle/
│   ├── document/
│   ├── object/
│   └── toolkit_outputs/
│
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd Day-12
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run OpenCV Practice Programs

```bash
python OpenCV_Practice/practice.py
```

### 5. Launch the Image Processing Toolkit

```bash
python Image_Processing_Toolkit/app.py
```

After launching the application, open the local Gradio URL displayed in the terminal.

## Testing and Results

The project was tested through the following checks:

- All 14 OpenCV practice programs executed successfully.
- All 17 image processing toolkit operations were tested.
- Image upload and input validation were verified.
- Invalid files and unexpected inputs were handled correctly.
- All five image categories were processed successfully.
- A total of 80 challenge images were generated and verified.
- Processed images were checked for successful loading.
- The Gradio application launched successfully and returned HTTP 200 during the local server test.

## Learning Outcomes

Through this project, I gained practical experience in:

- Understanding image representation using NumPy arrays.
- Reading, displaying, and saving images with OpenCV.
- Understanding BGR, RGB, and grayscale color formats.
- Performing basic image processing operations.
- Drawing shapes and adding text to images.
- Handling image uploads and validating user inputs.
- Building an interactive image processing application with Gradio.
- Organizing and testing image processing outputs.

## Conclusion

This project strengthened my understanding of OpenCV fundamentals and basic image processing techniques. By combining individual practice programs with an interactive Gradio application, I gained hands-on experience in building a functional image processing toolkit using Python.

**Project Status: Completed and Tested.**