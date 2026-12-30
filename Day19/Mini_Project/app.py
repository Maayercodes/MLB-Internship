import cv2
import numpy as np
import gradio as gr
import os

os.makedirs("outputs", exist_ok=True)


def segment_image(image):

    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    _, binary = cv2.threshold(
        gray, 127, 255, cv2.THRESH_BINARY
    )

    adaptive = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        11,
        2
    )

    otsu_value, otsu = cv2.threshold(
        gray,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    mask = otsu

    foreground = cv2.bitwise_and(
        image,
        image,
        mask=mask
    )

    binary = cv2.cvtColor(binary, cv2.COLOR_GRAY2RGB)
    adaptive = cv2.cvtColor(adaptive, cv2.COLOR_GRAY2RGB)
    otsu = cv2.cvtColor(otsu, cv2.COLOR_GRAY2RGB)

    foreground = cv2.cvtColor(
        foreground,
        cv2.COLOR_BGR2RGB
    )

    cv2.imwrite(
        "outputs/best_segmentation.png",
        foreground
    )

    return binary, adaptive, otsu, foreground


with gr.Blocks() as demo:

    gr.Markdown("# Document & Object Segmentation Tool")

    gr.Markdown(
        "Upload an image to compare different segmentation techniques."
    )

    input_image = gr.Image(
        label="Upload Image",
        type="numpy"
    )

    button = gr.Button("Segment Image")

    with gr.Row():
        binary_output = gr.Image(label="Binary Thresholding")
        adaptive_output = gr.Image(label="Adaptive Thresholding")

    with gr.Row():
        otsu_output = gr.Image(label="Otsu Thresholding")
        foreground_output = gr.Image(label="Foreground Segmentation")

    button.click(
        fn=segment_image,
        inputs=input_image,
        outputs=[
            binary_output,
            adaptive_output,
            otsu_output,
            foreground_output
        ]
    )


demo.launch()