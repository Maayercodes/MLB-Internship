
import cv2
import numpy as np
import gradio as gr
import os

# Setup output folder
os.makedirs("outputs", exist_ok=True)


# Feature matching function
def match_features(image1, image2):

    if image1 is None or image2 is None:

        return None, "Please upload both images."

    # Convert images to grayscale
    gray1 = cv2.cvtColor(
        image1,
        cv2.COLOR_RGB2GRAY
    )

    gray2 = cv2.cvtColor(
        image2,
        cv2.COLOR_RGB2GRAY
    )

    # Initialize ORB
    orb = cv2.ORB_create(nfeatures=1500)

    # Detect keypoints and descriptors
    kp1, des1 = orb.detectAndCompute(gray1, None)
    kp2, des2 = orb.detectAndCompute(gray2, None)

    # Check descriptors
    if des1 is None or des2 is None:

        return None, (
            f"Image 1 Keypoints: {len(kp1)}\n"
            f"Image 2 Keypoints: {len(kp2)}\n"
            "Good Matches: 0\n"
            "Not enough features found."
        )

    # Initialize Brute Force Matcher
    bf = cv2.BFMatcher(cv2.NORM_HAMMING)

    # KNN matching
    matches = bf.knnMatch(
        des1,
        des2,
        k=2
    )

    # Filter good matches
    good_matches = []

    for pair in matches:

        if len(pair) == 2:

            m, n = pair

            if m.distance < 0.75 * n.distance:

                good_matches.append(m)

    # Draw matched features
    matched_image = cv2.drawMatches(
        image1,
        kp1,
        image2,
        kp2,
        good_matches[:100],
        None,
        flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS
    )

    # Save matching result
    output_path = "outputs/matched_features.jpg"

    cv2.imwrite(
        output_path,
        cv2.cvtColor(
            matched_image,
            cv2.COLOR_RGB2BGR
        )
    )

    # Generate summary
    summary = f"""
FEATURE MATCHING RESULTS

Image 1 Keypoints: {len(kp1)}

Image 2 Keypoints: {len(kp2)}

Total Good Matches: {len(good_matches)}

Displayed Matches: {min(len(good_matches), 100)}
"""

    return matched_image, summary


# Gradio Interface
with gr.Blocks(
    theme=gr.themes.Soft(),
    title="Image Feature Matching System"
) as app:

    gr.Markdown(
        """
        # Image Feature Matching System

        Upload two similar images to detect and match
        their common visual features using ORB.
        """
    )

    with gr.Row():

        image1 = gr.Image(
            type="numpy",
            label="Upload First Image"
        )

        image2 = gr.Image(
            type="numpy",
            label="Upload Second Image"
        )

    match_button = gr.Button(
        "Match Features",
        variant="primary"
    )

    matched_output = gr.Image(
        label="Matched Features"
    )

    summary_output = gr.Textbox(
        label="Matching Statistics",
        lines=8
    )

    match_button.click(
        fn=match_features,
        inputs=[image1, image2],
        outputs=[matched_output, summary_output]
    )

    gr.Markdown(
        """
        ---
        Powered by Python | OpenCV | ORB | Gradio
        """
    )


# Launch application
if __name__ == "__main__":

    app.launch()
