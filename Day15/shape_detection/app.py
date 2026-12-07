import os
import cv2
import numpy as np
import gradio as gr

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_DIR = os.path.join(BASE_DIR, "input_images")
OUTPUT_DIR = os.path.join(BASE_DIR, "output_images")

os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)


def make_polygon_points(center_x, center_y, radius, sides, angle_offset=0.0):
    """Create vertex points for a regular polygon (triangle, pentagon, hexagon)."""
    points = []
    for i in range(sides):
        angle = angle_offset + (2.0 * np.pi * i / sides)
        x = int(center_x + radius * np.cos(angle))
        y = int(center_y + radius * np.sin(angle))
        points.append([x, y])
    return np.array(points, dtype=np.int32)


def generate_sample_images():
    """Automatically create 12 sample shape images inside input_images/ if missing."""
    sample_specs = [
        ("sample_01_basic_shapes.png", (245, 245, 245), [
            ("circle", (150, 160), 65, (200, 70, 50)),
            ("square", (340, 100, 120, 120), (50, 160, 70)),
            ("triangle", (160, 360), 75, (40, 110, 210)),
            ("rectangle", (310, 310, 180, 100), (160, 60, 170)),
        ]),
        ("sample_02_dark_bg_mix.png", (30, 35, 45), [
            ("circle", (140, 140), 60, (80, 220, 255)),
            ("pentagon", (370, 150), 70, (100, 255, 140)),
            ("hexagon", (160, 360), 72, (255, 190, 80)),
            ("square", (330, 300, 110, 110), (240, 120, 220)),
        ]),
        ("sample_03_circles_and_squares.png", (250, 248, 240), [
            ("circle", (130, 130), 55, (180, 50, 50)),
            ("circle", (380, 140), 75, (50, 130, 190)),
            ("square", (90, 280, 110, 110), (40, 150, 80)),
            ("square", (320, 290, 130, 130), (140, 90, 40)),
        ]),
        ("sample_04_triangles_and_polygons.png", (235, 242, 250), [
            ("triangle", (140, 150), 70, (30, 90, 190)),
            ("triangle", (380, 150), 80, (190, 60, 90)),
            ("pentagon", (150, 360), 68, (50, 140, 60)),
            ("hexagon", (370, 360), 72, (130, 70, 160)),
        ]),
        ("sample_05_rectangles_variety.png", (245, 240, 235), [
            ("rectangle", (50, 70, 190, 90), (60, 90, 180)),
            ("rectangle", (300, 60, 140, 200), (170, 80, 50)),
            ("square", (80, 290, 120, 120), (50, 140, 120)),
            ("rectangle", (260, 330, 200, 85), (140, 50, 140)),
        ]),
        ("sample_06_colorful_dark.png", (25, 25, 30), [
            ("triangle", (140, 140), 65, (90, 230, 230)),
            ("rectangle", (270, 80, 180, 100), (120, 240, 120)),
            ("circle", (150, 360), 70, (255, 160, 100)),
            ("hexagon", (370, 350), 68, (220, 150, 255)),
        ]),
        ("sample_07_pentagons_hexagons.png", (248, 248, 248), [
            ("pentagon", (140, 140), 65, (50, 100, 170)),
            ("pentagon", (370, 140), 75, (160, 70, 50)),
            ("hexagon", (140, 360), 72, (50, 140, 90)),
            ("hexagon", (370, 360), 62, (130, 60, 150)),
        ]),
        ("sample_08_large_and_small.png", (240, 245, 240), [
            ("circle", (140, 150), 80, (190, 60, 60)),
            ("circle", (380, 120), 40, (60, 120, 190)),
            ("square", (90, 320, 90, 90), (60, 150, 70)),
            ("rectangle", (250, 280, 200, 130), (150, 90, 40)),
        ]),
        ("sample_09_warm_background.png", (220, 235, 245), [
            ("triangle", (140, 140), 70, (40, 80, 160)),
            ("circle", (370, 140), 60, (170, 50, 90)),
            ("square", (90, 300, 115, 115), (40, 130, 70)),
            ("pentagon", (360, 355), 70, (120, 70, 150)),
        ]),
        ("sample_10_navy_background.png", (50, 30, 25), [
            ("square", (75, 75, 120, 120), (140, 235, 255)),
            ("triangle", (365, 140), 72, (140, 255, 180)),
            ("rectangle", (70, 310, 190, 100), (255, 200, 130)),
            ("circle", (375, 360), 65, (230, 160, 255)),
        ]),
        ("sample_11_six_shapes.png", (246, 246, 246), [
            ("circle", (110, 120), 50, (180, 60, 60)),
            ("square", (220, 70, 95, 95), (60, 150, 70)),
            ("triangle", (410, 125), 55, (50, 110, 190)),
            ("rectangle", (60, 290, 140, 85), (150, 80, 40)),
            ("pentagon", (280, 335), 55, (140, 60, 150)),
            ("hexagon", (425, 335), 55, (40, 140, 140)),
        ]),
        ("sample_12_clean_duo.png", (35, 45, 35), [
            ("hexagon", (160, 170), 80, (130, 240, 210)),
            ("rectangle", (280, 110, 160, 110), (240, 210, 120)),
            ("triangle", (160, 370), 75, (255, 170, 150)),
            ("circle", (370, 360), 70, (170, 220, 255)),
        ]),
    ]

    for filename, bg_color, shapes in sample_specs:
        filepath = os.path.join(INPUT_DIR, filename)
        if os.path.exists(filepath):
            continue

        canvas = np.full((500, 520, 3), bg_color, dtype=np.uint8)

        for shape in shapes:
            kind = shape[0]
            if kind == "circle":
                _, center, radius, color = shape
                cv2.circle(canvas, center, radius, color, -1)
            elif kind in ("square", "rectangle"):
                _, (x, y, w, h), color = shape
                cv2.rectangle(canvas, (x, y), (x + w, y + h), color, -1)
            elif kind == "triangle":
                _, (cx, cy), radius, color = shape
                pts = make_polygon_points(cx, cy, radius, 3, angle_offset=-np.pi / 2)
                cv2.fillPoly(canvas, [pts], color)
            elif kind == "pentagon":
                _, (cx, cy), radius, color = shape
                pts = make_polygon_points(cx, cy, radius, 5, angle_offset=-np.pi / 2)
                cv2.fillPoly(canvas, [pts], color)
            elif kind == "hexagon":
                _, (cx, cy), radius, color = shape
                pts = make_polygon_points(cx, cy, radius, 6)
                cv2.fillPoly(canvas, [pts], color)

        cv2.imwrite(filepath, canvas)


def list_sample_files():
    """Return sorted list of sample image filenames in input_images/."""
    files = []
    for name in sorted(os.listdir(INPUT_DIR)):
        if name.lower().endswith((".png", ".jpg", ".jpeg", ".bmp")):
            files.append(name)
    return files


def identify_shape(contour):
    """Identify a shape using approxPolyDP corner count and simple if/else rules."""
    area = cv2.contourArea(contour)
    perimeter = cv2.arcLength(contour, True)
    approx = cv2.approxPolyDP(contour, 0.02 * perimeter, True)
    corners = len(approx)
    x, y, w, h = cv2.boundingRect(approx)

    if corners == 3:
        shape_name = "Triangle"
    elif corners == 4:
        aspect_ratio = w / float(h)
        if 0.90 <= aspect_ratio <= 1.10:
            shape_name = "Square"
        else:
            shape_name = "Rectangle"
    elif corners > 7:
        circularity = (4.0 * np.pi * area) / (perimeter * perimeter) if perimeter > 0 else 0
        if circularity > 0.70:
            shape_name = "Circle"
        else:
            shape_name = "Polygon"
    else:
        shape_name = "Polygon"

    return shape_name, area, perimeter, (x, y, w, h)


def build_stats_html(shape_rows):
    """Build modern HTML statistics cards for detected shape counts."""
    counts = {
        "Total": len(shape_rows),
        "Circle": 0,
        "Rectangle": 0,
        "Square": 0,
        "Triangle": 0,
        "Polygon": 0,
    }

    for row in shape_rows:
        shape_name = row[1]
        if shape_name in counts:
            counts[shape_name] += 1
        else:
            counts["Polygon"] += 1

    return f"""
    <div class="stats-grid">
        <div class="stat-card stat-highlight">
            <div class="stat-label">Total Shapes</div>
            <div class="stat-value">{counts['Total']}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Circles</div>
            <div class="stat-value">{counts['Circle']}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Rectangles</div>
            <div class="stat-value">{counts['Rectangle']}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Squares</div>
            <div class="stat-value">{counts['Square']}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Triangles</div>
            <div class="stat-value">{counts['Triangle']}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Other Polygons</div>
            <div class="stat-value">{counts['Polygon']}</div>
        </div>
    </div>
    """


def detect_shapes_in_image(image_bgr, image_name):
    """Run contour and shape detection on a BGR image and save 3 output images."""
    if image_bgr is None:
        return None, None, None, [], build_stats_html([]), "Please select or upload a valid image."

    original = image_bgr.copy()

    # Step 1: Convert to grayscale
    gray = cv2.cvtColor(original, cv2.COLOR_BGR2GRAY)

    # Step 2: Apply thresholding (normal or inverse based on background brightness)
    if np.mean(gray) > 127:
        _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    else:
        _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    # Step 3: Find contours
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # Step 4: Draw all detected contours on a copy of the original image
    contour_image = original.copy()
    cv2.drawContours(contour_image, contours, -1, (0, 255, 0), 3)

    # Step 5: Identify each shape, draw bounding box and label
    final_image = original.copy()
    table_rows = []
    object_number = 0
    text_color = (20, 20, 20) if np.mean(gray) > 127 else (255, 255, 255)

    for contour in contours:
        area = cv2.contourArea(contour)
        if area < 200:
            continue

        object_number += 1
        shape_name, area, perimeter, (x, y, w, h) = identify_shape(contour)

        cv2.rectangle(final_image, (x, y), (x + w, y + h), (0, 200, 0), 2)

        label_text = f"{object_number}. {shape_name}"
        label_y = y - 8 if y - 8 > 18 else y + 20
        cv2.putText(
            final_image,
            label_text,
            (x, label_y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            text_color,
            2,
            cv2.LINE_AA,
        )

        table_rows.append([object_number, shape_name, round(area, 1), round(perimeter, 1)])

    # Save all three output images with unique filenames
    stem = os.path.splitext(os.path.basename(image_name))[0]
    orig_path = os.path.join(OUTPUT_DIR, f"{stem}_original.png")
    cont_path = os.path.join(OUTPUT_DIR, f"{stem}_contours.png")
    final_path = os.path.join(OUTPUT_DIR, f"{stem}_final_shapes.png")

    ok1 = cv2.imwrite(orig_path, original)
    ok2 = cv2.imwrite(cont_path, contour_image)
    ok3 = cv2.imwrite(final_path, final_image)

    stats_html = build_stats_html(table_rows)

    if object_number == 0:
        status_html = '<div class="status-pill status-warn">No shapes detected in this image.</div>'
    elif ok1 and ok2 and ok3:
        status_html = (
            f'<div class="status-pill status-ok">Detected {object_number} shapes '
            f'&bull; Saved outputs as {stem}_*.png</div>'
        )
    else:
        status_html = '<div class="status-pill status-warn">Detected shapes, but some output files failed to save.</div>'

    return original, contour_image, final_image, table_rows, stats_html, status_html


def on_sample_select(sample_name):
    """Switch source to Built-in Sample when dropdown changes."""
    return "Built-in Sample"


def on_upload_change(uploaded_rgb):
    """Switch source automatically when user uploads or clears an image."""
    if uploaded_rgb is not None:
        return "Uploaded Image"
    return "Built-in Sample"


def run_detection(source_mode, sample_name, uploaded_rgb):
    """Gradio callback for the Detect Shapes button."""
    if source_mode == "Uploaded Image":
        if uploaded_rgb is None:
            warn = '<div class="status-pill status-warn">Please upload an image or switch Image Source to Built-in Sample.</div>'
            return None, None, None, build_stats_html([]), [], warn
        image_bgr = cv2.cvtColor(uploaded_rgb, cv2.COLOR_RGB2BGR)
        image_name = "uploaded_image.png"
    else:
        if not sample_name:
            warn = '<div class="status-pill status-warn">Please select a built-in sample image.</div>'
            return None, None, None, build_stats_html([]), [], warn
        sample_path = os.path.join(INPUT_DIR, sample_name)
        image_bgr = cv2.imread(sample_path)
        image_name = sample_name

    original, contour_img, final_img, table_rows, stats_html, status_html = detect_shapes_in_image(
        image_bgr, image_name
    )
    if original is None:
        return None, None, None, stats_html, [], status_html

    return (
        cv2.cvtColor(original, cv2.COLOR_BGR2RGB),
        cv2.cvtColor(contour_img, cv2.COLOR_BGR2RGB),
        cv2.cvtColor(final_img, cv2.COLOR_BGR2RGB),
        stats_html,
        table_rows,
        status_html,
    )


# Generate the 12 built-in sample images on startup
generate_sample_images()
SAMPLE_FILES = list_sample_files()
DEFAULT_SAMPLE = SAMPLE_FILES[0] if SAMPLE_FILES else None

CUSTOM_CSS = """
body, .gradio-container {
    background-color: #0B1120 !important;
    color: #F8FAFC !important;
    font-family: 'Inter', 'Segoe UI', system-ui, -apple-system, sans-serif !important;
}
.gradio-container {
    max-width: 1320px !important;
    margin: 0 auto !important;
    padding: 20px 24px !important;
}
.app-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 16px;
    padding-bottom: 18px;
    margin-bottom: 22px;
    border-bottom: 1px solid #1E293B;
}
.header-left {
    display: flex;
    align-items: center;
    gap: 14px;
}
.header-icon {
    width: 46px;
    height: 46px;
    border-radius: 12px;
    background: #151F32;
    border: 1px solid #2A3954;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #22D3EE;
}
.header-title {
    margin: 0;
    font-size: 1.75rem;
    font-weight: 700;
    color: #FFFFFF;
    letter-spacing: -0.02em;
}
.header-subtitle {
    margin: 4px 0 0 0;
    font-size: 0.95rem;
    color: #94A3B8;
}
.header-badge {
    background: rgba(99, 102, 241, 0.14);
    color: #A5B4FC;
    border: 1px solid rgba(99, 102, 241, 0.35);
    padding: 6px 14px;
    border-radius: 999px;
    font-size: 0.82rem;
    font-weight: 600;
}
.input-card, .result-card {
    background-color: #151F32 !important;
    border: 1px solid #24324B !important;
    border-radius: 14px !important;
    padding: 18px !important;
    transition: border-color 0.2s ease, transform 0.2s ease;
}
.result-card:hover {
    border-color: #3B4E73 !important;
}
.section-heading {
    margin: 0 0 12px 0;
    font-size: 1.05rem;
    font-weight: 600;
    color: #E2E8F0;
}
.card-title {
    margin: 0 0 10px 0;
    font-size: 0.92rem;
    font-weight: 600;
    color: #CBD5E1;
}
.detect-btn button {
    background-color: #6366F1 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-size: 0.98rem !important;
    padding: 12px 18px !important;
    transition: background-color 0.2s ease, transform 0.15s ease !important;
}
.detect-btn button:hover {
    background-color: #4F46E5 !important;
    transform: translateY(-1px);
}
.stats-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
    gap: 12px;
    margin: 14px 0;
}
.stat-card {
    background: #151F32;
    border: 1px solid #24324B;
    border-radius: 12px;
    padding: 14px 16px;
    transition: border-color 0.2s ease;
}
.stat-card:hover {
    border-color: #22D3EE;
}
.stat-highlight {
    border-color: rgba(99, 102, 241, 0.55);
}
.stat-label {
    font-size: 0.78rem;
    color: #94A3B8;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    margin-bottom: 6px;
}
.stat-value {
    font-size: 1.45rem;
    font-weight: 700;
    color: #F8FAFC;
}
.stat-highlight .stat-value {
    color: #22D3EE;
}
.status-pill {
    display: inline-block;
    padding: 7px 14px;
    border-radius: 999px;
    font-size: 0.85rem;
    font-weight: 500;
    margin-bottom: 10px;
}
.status-ok {
    background: rgba(34, 197, 94, 0.14);
    color: #4ADE80;
    border: 1px solid rgba(34, 197, 94, 0.35);
}
.status-warn {
    background: rgba(245, 158, 11, 0.14);
    color: #FBBF24;
    border: 1px solid rgba(245, 158, 11, 0.35);
}
.app-footer {
    text-align: center;
    margin-top: 24px;
    padding-top: 14px;
    border-top: 1px solid #1E293B;
    color: #64748B;
    font-size: 0.85rem;
}
"""


def build_app():
    """Build the modern dark-themed Gradio interface."""
    with gr.Blocks(title="Shape Detection System") as demo:
        gr.HTML(
            """
            <div class="app-header">
                <div class="header-left">
                    <div class="header-icon">
                        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <polygon points="12 3 21 19 3 19"></polygon>
                            <circle cx="17" cy="7" r="3"></circle>
                        </svg>
                    </div>
                    <div>
                        <h1 class="header-title">Shape Detection System</h1>
                        <p class="header-subtitle">Detect geometric shapes, contours, area, and perimeter using OpenCV.</p>
                    </div>
                </div>
                <span class="header-badge">OpenCV Powered</span>
            </div>
            """
        )

        with gr.Row(equal_height=False):
            # LEFT SECTION - Image Input
            with gr.Column(scale=4, elem_classes=["input-card"]):
                gr.HTML('<div class="section-heading">Image Input</div>')
                source_mode = gr.Radio(
                    choices=["Built-in Sample", "Uploaded Image"],
                    value="Built-in Sample",
                    label="Image Source",
                )
                sample_dropdown = gr.Dropdown(
                    choices=SAMPLE_FILES,
                    value=DEFAULT_SAMPLE,
                    label="Built-in Sample Images",
                )
                upload_input = gr.Image(
                    type="numpy",
                    label="Drag & Drop or Upload Image",
                    height=220,
                )
                detect_btn = gr.Button(
                    "Detect Shapes",
                    variant="primary",
                    elem_classes=["detect-btn"],
                )

            # RIGHT SECTION - Detection Results
            with gr.Column(scale=8):
                with gr.Row():
                    with gr.Column(elem_classes=["result-card"]):
                        gr.HTML('<div class="card-title">1. Original Image</div>')
                        original_out = gr.Image(show_label=False, height=250)

                    with gr.Column(elem_classes=["result-card"]):
                        gr.HTML('<div class="card-title">2. Contour Detection</div>')
                        contour_out = gr.Image(show_label=False, height=250)

                    with gr.Column(elem_classes=["result-card"]):
                        gr.HTML('<div class="card-title">3. Final Shape Detection</div>')
                        final_out = gr.Image(show_label=False, height=250)

                status_html = gr.HTML()
                stats_html = gr.HTML(value=build_stats_html([]))

                results_table = gr.Dataframe(
                    headers=["Object Number", "Detected Shape", "Area (px²)", "Perimeter (px)"],
                    datatype=["number", "str", "number", "number"],
                    label="Detected Objects Breakdown",
                    interactive=False,
                )

        gr.HTML('<div class="app-footer">Built with Python, OpenCV &amp; Gradio.</div>')

        sample_dropdown.change(
            fn=on_sample_select,
            inputs=[sample_dropdown],
            outputs=[source_mode],
        )
        upload_input.change(
            fn=on_upload_change,
            inputs=[upload_input],
            outputs=[source_mode],
        )
        detect_btn.click(
            fn=run_detection,
            inputs=[source_mode, sample_dropdown, upload_input],
            outputs=[original_out, contour_out, final_out, stats_html, results_table, status_html],
        )

        # Load the first sample automatically when the app opens
        demo.load(
            fn=run_detection,
            inputs=[source_mode, sample_dropdown, upload_input],
            outputs=[original_out, contour_out, final_out, stats_html, results_table, status_html],
        )

    return demo


if __name__ == "__main__":
    app = build_app()
    app.launch(
        theme=gr.themes.Base(
            primary_hue="indigo",
            secondary_hue="cyan",
            neutral_hue="slate",
        ),
        css=CUSTOM_CSS,
    )
