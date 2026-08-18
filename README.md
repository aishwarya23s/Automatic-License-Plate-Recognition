# 🚘 Automatic License Plate Recognition (ALPR)

> **An AI-powered Automatic License Plate Recognition system for detecting vehicle license plates and extracting license plate numbers using Deep Learning, Computer Vision, and OCR.**

---

## 📌 Overview

**Automatic License Plate Recognition (ALPR)** is a computer vision-based application designed to automatically detect vehicle license plates from images and live camera/video input and recognize the characters present on the detected plate.

This project combines **YOLOv8-based object detection**, **OpenCV image processing**, and **Optical Character Recognition (OCR)** to create an end-to-end license plate recognition pipeline.

The system is designed to reduce manual effort in identifying vehicle registration numbers and can serve as a foundation for applications such as:

* 🚦 Traffic monitoring
* 🅿️ Smart parking systems
* 🔐 Vehicle access control
* 🚔 Traffic violation monitoring
* 🏢 Security and surveillance
* 📋 Automated vehicle record management

---

## 🎯 Objectives

The primary objectives of this project are:

1. Automatically detect license plates from vehicle images or video.
2. Identify the location of the license plate using a trained YOLOv8 model.
3. Crop and preprocess the detected license plate.
4. Extract the alphanumeric characters using OCR.
5. Display the recognized license plate number.
6. Provide a foundation for real-time vehicle monitoring and automated record management.

---

## ✨ Key Features

### 🔍 License Plate Detection

Uses a custom-trained **YOLOv8 object detection model** to identify license plates within an image or video frame.

### 🔤 Automatic Number Recognition

The detected license plate is processed using OCR techniques to extract the characters from the plate.

### 🎥 Real-Time Camera Support

The application can process frames from a webcam/camera, making it suitable for real-time license plate detection scenarios.

### 🖼️ Image Processing

OpenCV is used for image handling and preprocessing to improve detection and OCR performance.

### 🤖 Deep Learning

The system uses **YOLOv8**, a modern object detection architecture, for license plate localization.

### 🗃️ Database Integration

The backend architecture includes database support using **SQLAlchemy and PyMySQL**, allowing recognized plate information to be stored and managed.

### 🌐 Flask Backend

A lightweight **Flask backend** provides the foundation for integrating the AI model with an application interface.

---

## 🧠 System Workflow

The complete ALPR pipeline works as follows:

```text
                 ┌──────────────────────┐
                 │   Image / Camera     │
                 │       Input          │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │    Frame Capture     │
                 │     & Processing     │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │      YOLOv8          │
                 │ License Plate        │
                 │     Detection        │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │  License Plate Crop  │
                 │    & Preprocessing   │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │        OCR           │
                 │ Character Extraction │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │ Recognized Plate     │
                 │       Number         │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │ Database / Application│
                 │      Storage         │
                 └──────────────────────┘
```

---

## 🛠️ Technology Stack

| Category                | Technologies            |
| ----------------------- | ----------------------- |
| Programming Language    | Python                  |
| Deep Learning           | YOLOv8                  |
| Object Detection        | Ultralytics YOLO        |
| Computer Vision         | OpenCV                  |
| OCR                     | Tesseract OCR / EasyOCR |
| Backend                 | Flask                   |
| Database ORM            | SQLAlchemy              |
| Database Connectivity   | PyMySQL                 |
| Numerical Processing    | NumPy                   |
| Image Processing        | Pillow                  |
| Development Environment | Visual Studio Code      |
| Version Control         | Git & GitHub            |

---

## 📂 Project Structure

```text
Automatic-License-Plate-Recognition/
│
├── app/
│   └── Application source files
│
├── datasets/
│   └── license-plates/
│       └── Dataset and annotation files
│
├── models/
│   └── Trained model files
│
├── runs/
│   └── detect/
│       └── Training and detection results
│
├── scripts/
│   └── Utility and processing scripts
│
├── .env
│
├── requirements.txt
│
└── yolov8n.pt
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/aishwarya23s/Automatic-License-Plate-Recognition.git
```

Navigate into the project:

```bash
cd Automatic-License-Plate-Recognition
```

---

### 2. Create a Virtual Environment

It is recommended to use a Python virtual environment.

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

---

### 3. Install Dependencies

Install all required Python packages:

```bash
pip install -r requirements.txt
```

The project dependencies include:

```text
Flask
OpenCV
NumPy
Pillow
PyTesseract
Ultralytics
SQLAlchemy
PyMySQL
EasyOCR
```

---

## 🔤 OCR Setup

This project supports OCR-based character recognition.

For Tesseract OCR, install the **Tesseract OCR engine** separately on your system.

After installation, ensure that the Tesseract executable is correctly configured in the Python application.

Example Windows configuration:

```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

The exact path may vary depending on the installation location.

---

## 🤖 YOLOv8 Model

The project uses **YOLOv8** through the Ultralytics framework.

The general detection process is:

```text
Input Frame
     ↓
YOLOv8 Model
     ↓
License Plate Detection
     ↓
Bounding Box
     ↓
Plate Cropping
     ↓
OCR Processing
     ↓
License Plate Number
```

The repository contains YOLO model files and training outputs under the `models/` and `runs/detect/` directories.

---

## 📷 Running the Application

After installing the dependencies and activating the virtual environment, run the application's Flask entry point from the appropriate project directory.

For example:

```bash
 python -m app.app  
```

If the project uses a different Flask entry file, run the corresponding application file inside the `app/` directory.

The application can then be accessed through the local Flask server.

---

## 🎥 Camera-Based Detection

The system can be used with a webcam or compatible camera source.

Typical workflow:

1. Start the application.
2. Allow camera access when requested.
3. Point the camera toward a vehicle.
4. Keep the license plate clearly visible.
5. The YOLOv8 model attempts to locate the plate.
6. The detected region is cropped.
7. OCR processes the cropped plate.
8. The recognized number is displayed or stored.

### 💡 Tips for Better Detection

For better results:

* Keep the vehicle reasonably close to the camera.
* Ensure the plate is clearly visible.
* Use adequate lighting.
* Avoid excessive motion blur.
* Keep the plate approximately horizontal.
* Avoid covering characters on the plate.
* Use a high-resolution camera when possible.

---

## 🧪 Model Training

The project includes training-related outputs under:

```text
runs/detect/
```

The general training workflow is:

```text
Dataset
   ↓
Image Annotation
   ↓
Dataset Preparation
   ↓
YOLOv8 Training
   ↓
Validation
   ↓
Best Model
   ↓
License Plate Detection
```

A custom YOLOv8 model can be trained using the Ultralytics framework.

Example:

```bash
yolo detect train data=data.yaml model=yolov8n.pt epochs=50 imgsz=640
```

The parameters can be adjusted according to the dataset and available hardware.

---

## 📊 Detection and Recognition Pipeline

### Step 1 — Input

The system receives an image, video frame, or camera frame.

### Step 2 — License Plate Detection

YOLOv8 identifies the license plate region and generates a bounding box.

### Step 3 — Cropping

The detected bounding box is used to extract the license plate from the original frame.

### Step 4 — Preprocessing

The plate image can be enhanced using techniques such as:

* Grayscale conversion
* Resizing
* Noise reduction
* Thresholding
* Contrast enhancement

### Step 5 — OCR

The processed plate image is passed to an OCR engine to identify the characters.

### Step 6 — Output

The recognized registration number can be displayed to the user and/or stored for further processing.

---

## 🗄️ Database Integration

The project includes database connectivity through:

* **SQLAlchemy**
* **PyMySQL**

This provides a foundation for storing recognized vehicle information.

Potential database records may include:

```text
Vehicle Number
Detection Date
Detection Time
Confidence Score
Image / Frame Reference
```

This can be extended for applications such as parking management, access control, and traffic monitoring.

---

## 🔐 Environment Configuration

If environment variables are required, create a `.env` file in the project directory.

Example:

```env
DATABASE_HOST=localhost
DATABASE_USER=root
DATABASE_PASSWORD=your_password
DATABASE_NAME=license_plate_db
```

> Do not upload real passwords, API keys, database credentials, or other secrets to GitHub.

---

## 📈 Advantages

* Automated license plate detection
* Reduces manual vehicle identification
* Supports real-time processing
* Uses modern deep learning techniques
* OCR-based number extraction
* Can be extended with database storage
* Suitable for multiple real-world applications
* Modular architecture allows future improvements

---

## ⚠️ Limitations

Recognition accuracy can vary depending on:

* Image quality
* Camera resolution
* Lighting conditions
* Vehicle speed
* Viewing angle
* Plate size
* Motion blur
* Occlusion
* Plate formatting
* OCR performance

For reliable real-world deployment, additional dataset training, preprocessing, validation, and model optimization may be required.

---

## 🚀 Future Enhancements

The project can be further enhanced with:

* [ ] Improved YOLOv8 model accuracy
* [ ] Better OCR preprocessing
* [ ] Multi-vehicle detection
* [ ] Real-time detection dashboard
* [ ] Automatic vehicle entry/exit logging
* [ ] Advanced database management
* [ ] Detection confidence filtering
* [ ] Duplicate detection prevention
* [ ] Date and time-based search
* [ ] CSV/Excel report generation
* [ ] Cloud database integration
* [ ] Web-based monitoring dashboard
* [ ] Deployment using Docker
* [ ] Edge-device deployment
* [ ] Traffic violation detection
* [ ] Smart parking integration

---

## 💼 Real-World Applications

### 🚔 Traffic Monitoring

Automatically identify vehicle registration numbers for traffic monitoring systems.

### 🅿️ Smart Parking

Automate vehicle entry and exit tracking in parking facilities.

### 🔐 Access Control

Use license plate recognition to control access to restricted areas.

### 🏢 Corporate Security

Maintain vehicle logs for offices, campuses, and gated communities.

### 🚦 Traffic Violation Management

The recognized plate number can be integrated with additional systems for identifying traffic violations.

---

## 🧩 Core Concepts Demonstrated

This project demonstrates practical implementation of:

* Computer Vision
* Deep Learning
* Object Detection
* YOLOv8
* Optical Character Recognition
* Image Processing
* Python Programming
* Flask Backend Development
* Database Integration
* Model Training
* Real-Time AI Applications

---

## 📌 Project Highlights

**Project Type:** AI / Machine Learning / Computer Vision

**Domain:** Automatic License Plate Recognition

**Primary Model:** YOLOv8

**OCR:** Tesseract OCR / EasyOCR

**Backend:** Flask

**Database:** MySQL-compatible database integration

**Language:** Python

**Application:** Image and camera-based license plate detection and recognition

---

## 👩‍💻 Author

**Iswarya S**

Computer Science and Engineering

GitHub:
https://github.com/aishwarya23s

---

## 📄 License

This project is intended for educational, research, and demonstration purposes.

Please ensure that any real-world deployment complies with applicable privacy, surveillance, traffic, and data-protection regulations.

---

## ⭐ Acknowledgements

This project makes use of open-source technologies and libraries including:

* Ultralytics YOLO
* OpenCV
* Tesseract OCR
* EasyOCR
* Flask
* NumPy
* Pillow
* SQLAlchemy
* PyMySQL

---

## ⭐ Conclusion

The **Automatic License Plate Recognition (ALPR)** project demonstrates how modern **Deep Learning, Computer Vision, and OCR technologies** can be combined to automatically detect and recognize vehicle license plates.

The system provides a strong foundation for developing intelligent transportation, parking, security, and vehicle-monitoring applications.

---

**⭐ If you find this project useful, consider giving the repository a star!**
