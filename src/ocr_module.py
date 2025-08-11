import pytesseract
import cv2

def crop_image(image, bbox, padding=5):
    x1, y1, x2, y2 = bbox
    h, w = image.shape[:2]
    # Add padding and ensure within bounds
    x1 = max(0, x1 - padding)
    y1 = max(0, y1 - padding)
    x2 = min(w, x2 + padding)
    y2 = min(h, y2 + padding)
    return image[y1:y2, x1:x2]

def ocr_printed(cropped_img):
    gray = cv2.cvtColor(cropped_img, cv2.COLOR_BGR2GRAY)
    # Light preprocessing for printed text
    gray = cv2.medianBlur(gray, 3)
    return pytesseract.image_to_string(
        gray,
        lang='eng+hin+tel',
        config='--psm 6'
    ).strip()

def ocr_handwritten(cropped_img):
    gray = cv2.cvtColor(cropped_img, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return pytesseract.image_to_string(
        binary,
        lang='eng+hin+tel',
        config='--psm 6'
    ).strip()
