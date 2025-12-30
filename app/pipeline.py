import os
import uuid
import cv2
from datetime import datetime
from dotenv import load_dotenv
from .detector import PlateDetector
from .ocr import OCR
from .db import add_log

load_dotenv()
YOLO_WEIGHTS = os.getenv("YOLO_WEIGHTS")
TESSERACT_PATH = os.getenv("TESSERACT_PATH")

detector = PlateDetector(YOLO_WEIGHTS)
ocr = OCR(tesseract_path=TESSERACT_PATH, use_easyocr=False)

CAPTURE_DIR = os.path.join(os.path.dirname(__file__), "static", "captures")
os.makedirs(CAPTURE_DIR, exist_ok=True)

def process_frame(frame_bgr):
    """
    Returns: annotated_frame, best_plate_text or None
    """
    plates = detector.detect_plates(frame_bgr)
    print("Detected plates:", plates)  # Add this line for debugging
    best_text, best_conf = None, 0.0

    for (x1, y1, x2, y2, conf) in plates:
        # draw
        cv2.rectangle(frame_bgr, (x1,y1), (x2,y2), (0,255,0), 2)
        plate_img = detector.crop(frame_bgr, (x1,y1,x2,y2,conf))
        text = ocr.read_text(plate_img)
        print("OCR result:", text)  # Add this line for debugging

        # keep the highest-confidence detection
        if text and len(text) >= 7 and conf > best_conf:
            best_text, best_conf = text, conf
            # put text overlay
            cv2.putText(frame_bgr, f"{text} ({conf:.2f})",
                        (x1, max(0, y1-10)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)

    # Save a snapshot & DB log when a plate is found
    if best_text:
        filename = f"{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}_{best_text}_{uuid.uuid4().hex[:6]}.jpg"
        save_path = os.path.join(CAPTURE_DIR, filename)
        cv2.imwrite(save_path, frame_bgr)
        rel_path = f"static/captures/{filename}"
        add_log(best_text, float(best_conf), rel_path)

    return frame_bgr, best_text
