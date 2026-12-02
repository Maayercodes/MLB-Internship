# OpenCV Image Processing Toolkit

## 1. Project Overview
The **OpenCV Image Processing Toolkit** is a beginner-friendly Computer Vision project built with Python, OpenCV, NumPy, Matplotlib, and Gradio. It includes 14 foundational OpenCV practice programs and an interactive Gradio web application where users can upload images, apply image processing operations, compare original and processed images side by side, and download the results.

## 2. Project Objectives
- Learn core Computer Vision and OpenCV fundamentals using clean, beginner-friendly Python code.
- Understand how images are represented as NumPy arrays (height, width, channels).
- Build an interactive web interface using Gradio without writing HTML/CSS/JavaScript.
- Practice input validation and safe error handling so the application never crashes on invalid inputs.
- Apply every supported image processing operation to five different sample images.

## 3. Technologies Used
- **Python 3.10**
- **OpenCV (`cv2`)** — Reading, editing, drawing on, and saving images.
- **NumPy (`numpy`)** — Working with image pixel arrays and polygon coordinates.
- **Matplotlib (`matplotlib`)** — Displaying and saving visual previews in practice scripts.
- **Gradio (`gradio`)** — Creating the interactive web application UI.
- **OS (`os`)** — Managing folder paths, file sizes, and output directories.

## 4. Project Folder Structure
```text
Day-12/
├── OpenCV_Practice/
│   ├── practice.py
│   └── outputs/
├── Image_Processing_Toolkit/
│   ├── app.py
│   └── five_image_challenge.py
├── Sample_Images/
│   ├── landscape.jpg
│   ├── person.jpg
│   ├── vehicle.jpg
│   ├── document.jpg
│   └── object.jpg
├── Processed_Images/
│   ├── landscape/
│   ├── person/
│   ├── vehicle/
│   ├── document/
│   ├── object/
│   └── toolkit_outputs/
├── README.md
└── requirements.txt
```

## 5. Features and Functionalities
### Basic Operations
- Upload an image and preview the original image
- Convert image to grayscale
- Resize image to custom width and height
- Crop image using `X1, Y1, X2, Y2` coordinates
- Rotate image by `90°`, `180°`, and `270°`
- Flip image horizontally and vertically
- Draw shapes: rectangle, circle, line, and polygon
- Add custom text and today's date
- Save and download processed images

### Bonus Features
- Adjust brightness
- Adjust contrast
- Convert BGR to RGB
- Compare BGR and RGB side by side
- View original and processed images side by side

### Input Validation & Error Handling
- Displays `"Please upload an image before proceeding."` when no image is uploaded.
- Displays `"Invalid file. Please upload a valid image."` when a non-image or unreadable file is provided.
- Validates resize dimensions, crop boundaries, text input, and contrast values.
- Uses `try/except` blocks so Python tracebacks are never shown to the user.

## 6. Installation Instructions
1. Open your terminal in the `Day-12` folder.
2. Install the required Python libraries using `pip`:
   ```bash
   pip install -r requirements.txt
   ```

## 7. How to Run the Application
### Run the 14 OpenCV Practice Programs
```bash
python OpenCV_Practice/practice.py
```

### Run the Gradio Web Application
```bash
python Image_Processing_Toolkit/app.py
```
Then open the local URL shown in your terminal (usually `http://127.0.0.1:7860`) in your web browser.

### Run the Five-Image Challenge
```bash
python Image_Processing_Toolkit/five_image_challenge.py
```

## 8. BGR vs RGB Explanation
OpenCV loads color images in **BGR** (Blue, Green, Red) channel order by default, whereas Gradio, Matplotlib, and web browsers expect **RGB** (Red, Green, Blue). If you display a BGR image directly in Gradio or Matplotlib without converting it, red and blue colors appear swapped. Using `cv2.cvtColor(image, cv2.COLOR_BGR2RGB)` fixes the colors for display.

## 9. What Grayscale Images Are and Why They Are Used
A grayscale image has only **1 channel** representing pixel brightness from `0` (black) to `255` (white), instead of 3 color channels (Blue, Green, Red). Grayscale images use one-third as much memory and make many Computer Vision tasks (such as edge detection and document processing) simpler and faster.

## 10. OpenCV Functions Used and Their Purposes
- `cv2.imread()` — Loads an image from a file path into a NumPy array.
- `cv2.imwrite()` — Saves an image array to a file.
- `cv2.cvtColor()` — Converts between color spaces (`BGR2GRAY`, `BGR2RGB`, `GRAY2RGB`).
- `cv2.resize()` — Changes image width and height.
- `cv2.rotate()` — Rotates an image by 90°, 180°, or 270°.
- `cv2.flip()` — Flips an image horizontally (`1`) or vertically (`0`).
- `cv2.rectangle()` — Draws a rectangle on an image.
- `cv2.circle()` — Draws a circle on an image.
- `cv2.line()` — Draws a straight line on an image.
- `cv2.polylines()` — Draws a polygon from a list of points.
- `cv2.putText()` — Writes text onto an image.
- `cv2.convertScaleAbs()` — Adjusts image contrast (`alpha`) and brightness (`beta`).

## 11. Challenges Faced and How They Were Solved
- **Color mismatch between OpenCV and Gradio/Matplotlib:** Solved by converting BGR images to RGB using `cv2.cvtColor(..., cv2.COLOR_BGR2RGB)` before displaying them, while keeping BGR for `cv2.imwrite()` when saving.
- *(Add any personal challenges you experienced during your internship work here.)*

## 12. Five-Image Challenge Details
All 16 image processing outputs (grayscale, resize, crop, rotate 90°/180°/270°, horizontal/vertical flip, rectangle, circle, line, polygon, custom text & date, brightness, contrast, and BGR vs RGB comparison) were applied to all 5 sample images:
- `Sample_Images/landscape.jpg` → `Processed_Images/landscape/`
- `Sample_Images/person.jpg` → `Processed_Images/person/`
- `Sample_Images/vehicle.jpg` → `Processed_Images/vehicle/`
- `Sample_Images/document.jpg` → `Processed_Images/document/`
- `Sample_Images/object.jpg` → `Processed_Images/object/`

## 13. Screenshots
*(Add screenshots of your running Gradio web app and sample outputs here.)*

## 14. Future Improvements
- Add blur and edge detection (Canny) filters.
- Allow users to pick custom colors and line thicknesses for drawing shapes.
- Support batch processing of multiple uploaded images at once.
