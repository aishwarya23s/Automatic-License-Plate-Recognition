# ocr placeholder - later call pytesseract/easyocr here
def read_plate(image):
    return ""   # TODO: return cleaned plate string
import cv2
import os
import pytesseract
import re
try:
    import easyocr
except Exception:
    easyocr = None

ALNUM_REGEX = re.compile(r"[A-Z0-9]")

# Indian formats (common): TN23AB1234, KL07BX4567, MH12DE1433, etc.
INDIA_PLATE_REGEX = re.compile(
    r"\b([A-Z]{2}\s*\d{1,2}\s*[A-Z]{1,2}\s*\d{3,4})\b"
)

def _clean_text(text: str) -> str:
    # Uppercase, keep only A-Z0-9
    t = "".join(ch for ch in text.upper() if ALNUM_REGEX.match(ch))
    # Try to insert minimal spacing for readability (optional)
    return t

def format_indian_plate(text: str) -> str:
    # Best-effort formatting: TN23AB1234
    # You can add smarter rules if needed
    m = INDIA_PLATE_REGEX.search(text)
    if m:
        return m.group(1).replace(" ", "")
    return text

def preprocess_for_ocr(plate_bgr):
    gray = cv2.cvtColor(plate_bgr, cv2.COLOR_BGR2GRAY)
    gray = cv2.bilateralFilter(gray, 7, 75, 75)
    # adaptive threshold works well for variable lighting
    th = cv2.adaptiveThreshold(gray, 255,
                               cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                               cv2.THRESH_BINARY, 31, 10)
    return th

class OCR:
    def __init__(self, tesseract_path=None, use_easyocr=False):
        self.use_easyocr = use_easyocr and easyocr is not None
        if tesseract_path:
            pytesseract.pytesseract.tesseract_cmd = tesseract_path
        if self.use_easyocr:
            # English works fine for plates
            self.reader = easyocr.Reader(['en'], gpu=False)

    def read_text(self, plate_bgr):
        pre = preprocess_for_ocr(plate_bgr)

        if self.use_easyocr:
            res = self.reader.readtext(pre, detail=0, paragraph=True)
            raw = "".join(res)
        else:
            config = r'--oem 3 --psm 7 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
            raw = pytesseract.image_to_string(pre, config=config)

        cleaned = _clean_text(raw)
        return format_indian_plate(cleaned)
