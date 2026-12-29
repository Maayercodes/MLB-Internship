
import gradio as gr
import easyocr
import os

# Setup output folder
os.makedirs("extracted_text", exist_ok=True)

# Initialize EasyOCR
print("Loading EasyOCR model...")

reader = easyocr.Reader(['en'], gpu=False)

print("EasyOCR Ready!")


# OCR function
def extract_text(image_path):

    if image_path is None:
        return None, "Please upload an image first.", None

    # Read image using EasyOCR
    results = reader.readtext(image_path)

    # Extract recognized text
    extracted_text = ""

    for detection in results:

        text = detection[1]

        extracted_text += text + "\n"

    # Handle empty results
    if not extracted_text.strip():
        extracted_text = "No text detected in this image."

    # Save extracted text
    output_path = os.path.abspath(
        "extracted_text/extracted_text.txt"
    )

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(extracted_text)

    return image_path, extracted_text, output_path


# Gradio Interface
with gr.Blocks(title="OCR Document Reader", theme=gr.themes.Soft()) as app:

    gr.Markdown(
        """
        # OCR Document Reader

        Upload an image and extract its text using EasyOCR.

        Read text from documents, receipts, books and signboards.
        """
    )

    with gr.Row():

        with gr.Column():

            input_image = gr.Image(
                type="filepath",
                label="Upload Document Image"
            )

            extract_button = gr.Button(
                "Extract Text",
                variant="primary"
            )

        with gr.Column():

            original_image = gr.Image(
                type="filepath",
                label="Original Image"
            )

            extracted_output = gr.Textbox(
                label="Extracted Text",
                lines=12,
                placeholder="Extracted text will appear here..."
            )

            download_file = gr.File(
                label="Download Extracted Text"
            )

    extract_button.click(
        fn=extract_text,
        inputs=input_image,
        outputs=[
            original_image,
            extracted_output,
            download_file
        ]
    )

    gr.Markdown(
        """
        ---
        **Powered by:** Python | EasyOCR | Gradio
        """
    )


# Launch application
if __name__ == "__main__":

    app.launch()
