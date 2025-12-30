import os
from flask import Flask, render_template, Response, jsonify
from dotenv import load_dotenv
import cv2
from .pipeline import process_frame
from .db import init_db, SessionLocal, VehicleLog

load_dotenv()

app = Flask(__name__, template_folder="templates", static_folder="static")
init_db()

# Use 0 for webcam; replace with path for a video file e.g. "samples/test.mp4"
VIDEO_SOURCE = 0

def gen_frames():
    cap = cv2.VideoCapture(VIDEO_SOURCE)
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        frame, _ = process_frame(frame)
        # encode jpeg
        ret, buffer = cv2.imencode('.jpg', frame)
        if not ret:
            continue
        frame_bytes = buffer.tobytes()
        yield (b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/video_feed")
def video_feed():
    return Response(gen_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route("/logs")
def logs_page():
    return render_template("logs.html")

@app.route("/api/logs")
def api_logs():
    with SessionLocal() as db:
        rows = db.query(VehicleLog).order_by(VehicleLog.id.desc()).limit(200).all()
        data = [{
            "id": r.id,
            "plate": r.plate,
            "confidence": r.confidence,
            "image_path": r.image_path,
            "created_at": r.created_at.strftime("%Y-%m-%d %H:%M:%S")
        } for r in rows]
        return jsonify(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
