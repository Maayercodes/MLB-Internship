import os
import cv2
import numpy as np

DATASET_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dataset")
os.makedirs(DATASET_DIR, exist_ok=True)


def make_document_page(title, lines, header_color=(140, 60, 30)):
    """Create a clean document page using OpenCV drawing functions."""
    page = np.full((1000, 760, 3), 246, dtype=np.uint8)

    # Add subtle paper grain
    noise = np.random.randint(-3, 4, page.shape)
    page = np.clip(page.astype(np.int16) + noise, 0, 255).astype(np.uint8)

    # Header banner
    cv2.rectangle(page, (40, 40), (720, 120), header_color, -1)
    cv2.putText(page, title, (60, 92), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 2, cv2.LINE_AA)

    # Document text lines
    y = 175
    for line in lines:
        cv2.putText(page, line, (55, y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (30, 30, 35), 2, cv2.LINE_AA)
        cv2.line(page, (55, y + 18), (705, y + 18), (210, 215, 220), 1)
        y += 55

    return page


def place_on_desk(page, dst_points, bg_color=(55, 62, 72)):
    """Warp a document page onto a desk background to simulate a tilted photo."""
    canvas_w, canvas_h = 1050, 1300
    h, w = page.shape[:2]

    src_points = np.float32([[0, 0], [w - 1, 0], [w - 1, h - 1], [0, h - 1]])
    dst_pts = np.float32(dst_points)

    matrix = cv2.getPerspectiveTransform(src_points, dst_pts)
    warped = cv2.warpPerspective(page, matrix, (canvas_w, canvas_h))

    mask = np.ones((h, w), dtype=np.uint8) * 255
    warped_mask = cv2.warpPerspective(mask, matrix, (canvas_w, canvas_h))

    # Create desk background with subtle noise
    desk = np.full((canvas_h, canvas_w, 3), bg_color, dtype=np.uint8)
    desk_noise = np.random.randint(-6, 7, desk.shape)
    desk = np.clip(desk.astype(np.int16) + desk_noise, 0, 255).astype(np.uint8)

    # Combine document and desk
    alpha = (warped_mask.astype(np.float32) / 255.0)[:, :, None]
    combined = warped.astype(np.float32) * alpha + desk.astype(np.float32) * (1.0 - alpha)
    return np.clip(combined, 0, 255).astype(np.uint8)


def add_shadow(image, strength=0.45):
    """Apply uneven diagonal lighting / shadow across the image."""
    h, w = image.shape[:2]
    y_idx, x_idx = np.mgrid[0:h, 0:w]
    gradient = np.clip((x_idx / w * 0.65 + y_idx / h * 0.35 - 0.3) * 3.5, 0.0, 1.0)
    factor = (1.0 - strength * gradient)[:, :, None]
    return np.clip(image.astype(np.float32) * factor, 0, 255).astype(np.uint8)


def create_all_samples():
    np.random.seed(12)

    # 1 to 5: Five clearly tilted documents for the mandatory challenge
    tilted_specs = [
        ("document1.jpg", "INVOICE #2026-01", [
            "Client: Horizon Analytics", "Date: Dec 04, 2026",
            "Item 1: GPU Server .......... $450.00", "Item 2: CV Pipeline ......... $600.00",
            "Tax (8%): $84.00", "Total Due: $1,134.00"
        ], [[170, 120], [920, 190], [860, 1180], [110, 1090]], (52, 65, 82)),

        ("document2.jpg", "GROCERY RECEIPT", [
            "Fresh Mart Market", "Receipt #88421",
            "Milk 1L ..................... $3.20", "Whole Wheat Bread ........... $2.50",
            "Coffee Beans ................ $9.80", "Total Paid: $15.50"
        ], [[210, 150], [900, 110], [950, 1140], [160, 1200]], (42, 54, 72)),

        ("document3.jpg", "INTERNSHIP FORM", [
            "Name: Hassan Ali", "Track: Computer Vision",
            "Module: Document Enhancement", "Tools: Python, OpenCV, Gradio",
            "Status: In Progress", "Signature: ____________"
        ], [[130, 180], [890, 120], [960, 1130], [190, 1210]], (60, 50, 45)),

        ("document4.jpg", "CERTIFICATE", [
            "Presented To: Hassan Ali", "Program: AI/ML Internship",
            "Module: OpenCV Image Processing", "Grade: Distinction",
            "Date: December 2026", "Director: Dr. S. Ahmed"
        ], [[150, 130], [910, 200], [850, 1190], [120, 1100]], (50, 60, 68)),

        ("document5.jpg", "BUSINESS LETTER", [
            "Meridian Research Labs", "Dear Intern,",
            "Please enhance the 5 tilted documents", "using perspective correction,",
            "denoising, contrast, and sharpening.", "Best regards, CV Team"
        ], [[190, 140], [930, 180], [870, 1170], [130, 1120]], (48, 52, 60)),
    ]

    for fname, title, lines, quad, bg in tilted_specs:
        page = make_document_page(title, lines)
        tilted = place_on_desk(page, quad, bg_color=bg)
        cv2.imwrite(os.path.join(DATASET_DIR, fname), tilted)

    # 6: Tilted document with shadow
    p6 = make_document_page("SHADOWED REPORT", [
        "Weekly Progress Summary", "Task: Perspective Correction",
        "Lighting: Diagonal Shadow", "Result: Readable Text"
    ])
    d6 = add_shadow(place_on_desk(p6, [[160, 140], [910, 170], [880, 1160], [130, 1120]]), strength=0.45)
    cv2.imwrite(os.path.join(DATASET_DIR, "document6.jpg"), d6)

    # 7: Straight scanned document
    p7 = make_document_page("SCANNED MEMO", [
        "Internal Office Memo", "To: Engineering Team",
        "Subject: Clean Scan Guidelines", "Keep lighting even when scanning."
    ])
    cv2.imwrite(os.path.join(DATASET_DIR, "document7.jpg"), p7)

    # 8: Mobile phone photo (slight tilt + uneven lighting)
    p8 = make_document_page("MOBILE PHOTO NOTE", [
        "Meeting Notes - Dec 04", "1. Review OpenCV pipeline",
        "2. Check batch outputs", "3. Update README"
    ])
    d8 = add_shadow(place_on_desk(p8, [[140, 150], [920, 130], [940, 1160], [130, 1180]], bg_color=(70, 58, 48)), strength=0.35)
    cv2.imwrite(os.path.join(DATASET_DIR, "document8.jpg"), d8)

    # 9: Slightly blurred document
    p9 = make_document_page("BLURRED LAB SHEET", [
        "Experiment #14", "Step 1: Grayscale",
        "Step 2: Bilateral Filter", "Step 3: Sharpen Kernel"
    ])
    d9 = cv2.GaussianBlur(place_on_desk(p9, [[170, 150], [900, 190], [860, 1170], [140, 1130]]), (5, 5), 0)
    cv2.imwrite(os.path.join(DATASET_DIR, "document9.jpg"), d9)

    # 10: Low-light / dark flat document
    p10 = make_document_page("LOW-LIGHT SCAN", [
        "Archive Record #402", "Condition: Underexposed",
        "Needs brightness and contrast", "enhancement for readability."
    ])
    d10 = np.clip(p10.astype(np.float32) * 0.5, 0, 255).astype(np.uint8)
    cv2.imwrite(os.path.join(DATASET_DIR, "document10.jpg"), d10)

    print("Created 10 sample document images in:", DATASET_DIR)


if __name__ == "__main__":
    create_all_samples()
