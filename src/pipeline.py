import cv2
from src.layout_detection import detect_layout
from src.ocr_module import crop_image, ocr_printed
from src.script_detection import detect_script
from src.semantic_parser import classify_semantic
from src.output_generator import generate_output

def run_pipeline(img_path, page_num=1):
    """
    Process a single preprocessed image and return JSON + Markdown for that page.
    """
    image = cv2.imread(img_path)
    if image is None:
        raise FileNotFoundError(f"Image not found: {img_path}")

    layout = detect_layout(img_path)
    page_blocks = []

    for block in layout:
        bbox = block["bbox"]
        cropped = crop_image(image, bbox)

        text = ocr_printed(cropped)
        script = detect_script(text[:50]) if text else "unknown"
        semantic = classify_semantic(text, block["type"], bbox)

        page_blocks.append({
            "type": block["type"],
            "semantic": semantic,
            "script": script,
            "text": text,
            "bbox": bbox,
            "confidence": block["confidence"]
        })

    # Return structured page output (JSON + Markdown)
    return generate_output(page_blocks, page_num=page_num)
