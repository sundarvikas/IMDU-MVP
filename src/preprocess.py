import os
import cv2
import numpy as np
from pdf2image import convert_from_path
from docx2pdf import convert  # DOCX to PDF

# ------------------ File Type Checkers ------------------
def is_pdf(file_path):
    return file_path.lower().endswith('.pdf')

def is_docx(file_path):
    return file_path.lower().endswith('.docx')

def is_image(file_path):
    return file_path.lower().endswith(('.png', '.jpg', '.jpeg'))

# ------------------ DOCX → PDF → Image Frames ------------------
def convert_docx_to_images(file_path):
    os.makedirs("temp", exist_ok=True)
    temp_pdf_path = os.path.join("temp", "converted.pdf")
    convert(file_path, temp_pdf_path)
    return convert_pdf_to_images(temp_pdf_path)

def convert_pdf_to_images(file_path, dpi=300):
    images = convert_from_path(file_path, dpi=dpi)
    os.makedirs("temp", exist_ok=True)
    image_paths = []
    for i, img in enumerate(images):
        path = f"temp/page_{i+1}.png"
        img.save(path)
        image_paths.append(path)
    return image_paths

# ------------------ Safer Preprocessing ------------------
def preprocess_image(image_path, save_path, aggressive_clean=False):
    print(f"\n📄 Processing: {image_path}")

    img = cv2.imread(image_path)
    if img is None:
        print("❌ Error: Cannot read image.")
        return

    # Step 1: Grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Step 2: CLAHE for shadow/lighting enhancement
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    enhanced = clahe.apply(gray)

    # Step 3: Mild Gaussian Blur
    blurred = cv2.GaussianBlur(enhanced, (1, 1), 0)  # Less aggressive

    # Step 4: Adaptive Thresholding
    binary = cv2.adaptiveThreshold(
        blurred, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        15, 10
    )

    if aggressive_clean:
        # Step 5: Morphological Opening
        kernel = np.ones((2, 2), np.uint8)
        opened = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel)

        # Step 6: Remove very small black dots
        num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(opened, connectivity=8)
        min_area = 20
        cleaned = np.ones_like(opened) * 255

        for i in range(1, num_labels):
            area = stats[i, cv2.CC_STAT_AREA]
            w = stats[i, cv2.CC_STAT_WIDTH]
            h = stats[i, cv2.CC_STAT_HEIGHT]
            if area >= min_area or (w > 5 and h > 5):
                cleaned[labels == i] = 0

        final = cv2.bitwise_not(cleaned)
    else:
        final = binary

    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    cv2.imwrite(save_path, final)
    print(f"✅ Saved: {save_path}")
