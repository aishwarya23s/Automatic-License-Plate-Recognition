# detector placeholder - later import YOLO/ultralytics here
def detect_plates(frame):
    return []   # TODO: return list of boxes (x1,y1,x2,y2,conf)
from ultralytics import YOLO
import cv2
import numpy as np
import os

class PlateDetector:
    def __init__(self, weights_path: str):
        if not os.path.exists(weights_path):
            raise FileNotFoundError(f"YOLO weights not found: {weights_path}")
        self.model = YOLO(weights_path)

    def detect_plates(self, frame_bgr):
        # Returns list of (x1,y1,x2,y2,conf)
        results = self.model.predict(source=frame_bgr, verbose=False)[0]
        plates = []
        for box in results.boxes:
            x1, y1, x2, y2 = box.xyxy[0].tolist()
            conf = float(box.conf[0])
            plates.append((int(x1), int(y1), int(x2), int(y2), conf))
        return plates

    @staticmethod
    def crop(frame_bgr, box):
        x1, y1, x2, y2, _ = box
        h, w = frame_bgr.shape[:2]
        x1, y1 = max(0, x1), max(0, y1)
        x2, y2 = min(w, x2), min(h, y2)
        return frame_bgr[y1:y2, x1:x2].copy()
