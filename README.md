# 🎯 Real-Time Object Detection & Counting System

[![Python Version](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue.svg)](https://www.python.org/)
[![YOLOv8](https://img.shields.io/badge/YOLO-v8n-brightgreen.svg)](https://github.com/ultralytics/ultralytics)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-orange.svg)](https://opencv.org/)
[![Streamlit App](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B.svg)](https://streamlit.io/)

A production-grade **Real-Time Object Detection & Analytical Counting System** built using **YOLOv8** and **OpenCV**, powered by an interactive **Streamlit Web Application**. This repository is designed to demonstrate high-performance, local computer vision inference on images, video files, and real-time webcam streams.

---

## ⚙️ How the Pipeline Works

```
      [Input Source] ➡️ [Preprocess Frame] ➡️ [YOLOv8 Inference] ➡️ [Confidence Filtering]
            │                                                                 │
            v                                                                 v
      [Streamlit UI] ⬅️ [Plot Annotated Frame] ⬅️ [HUD / Counter Overlay] ⬅️ [NMS Filtering]
```

---

## ✨ Features

- **Interactive Streamlit Web Dashboard**: Upload static images, adjust inference confidence thresholds on-the-fly, view side-by-side original/annotated comparisons, and analyze detection statistics.
- **Enhanced Webcam Feed**: A real-time camera processing feed with custom bounding box scaling, class-specific text overlay, and an HUD detection dashboard.
- **Video Compiler Utility**: Run high-performance batch inference on stored video files (`.mp4`, `.avi`, etc.) and output fully-compiled annotated files.
- **Static Image Batch Processor**: Command-line tool to quickly analyze a single image and save the results.
- **Local Execution**: Everything runs locally on CPU or GPU without sending data to external APIs.

---

## 🛠️ Installation & Setup

Follow these steps to set up the environment and run the project locally.

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/Object_Detection.git
cd Object_Detection
```

### 2. Initialize a Virtual Environment
```bash
# Create a virtual environment named .venv
python -m venv .venv
```

### 3. Activate the Environment
* **Windows (PowerShell)**:
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
* **macOS / Linux**:
  ```bash
  source .venv/bin/activate
  ```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🚀 Running the Applications

### 💻 1. Launch the Streamlit Web UI Dashboard
To run the interactive web application:
```bash
streamlit run app.py
```
*Upload any image (`.jpg`, `.png`, `.jpeg`) and use the slider in the sidebar to adjust the confidence threshold dynamically!*

### 🎥 2. Run the Enhanced Webcam Feed
To open a live webcam feed displaying a customized statistics HUD overlay:
```bash
python enhanced_detection.py
```
*Click inside the webcam window and press **`q`** to close the stream.*

### 📷 3. Process a Static Image via CLI
To process a static image and save the annotated result:
```bash
python detect_image.py <path_to_image>
```
*Example:*
```bash
python detect_image.py assets/city_street_test.png
```

### 🎞️ 4. Compile Detections onto a Video File
To run frame-by-frame inference on a video and compile the result into a new video:
```bash
python detect_video.py <path_to_video>
```

### 🔌 5. Run the Standard Webcam Feed
To run the standard OpenCV webcam loop showing default bounding boxes:
```bash
python yolo_detection.py
```

---

## 📂 Repository Directory Index

* **`app.py`**: The interactive Streamlit dashboard featuring custom CSS styling and analytical statistics.
* **`enhanced_detection.py`**: Real-time object detection displaying custom overlay counters and analytical statistics on top of BGR frames.
* **`detect_image.py`**: Batch processor running YOLOv8 detection on static images.
* **`detect_video.py`**: Frame-by-frame compiler that runs YOLOv8 on recorded videos and outputs fully rendered `.mp4` video files.
* **`yolo_detection.py`**: Standard real-time object detection using live webcam stream.
* **`webcam_test.py`**: A helper script to test if the OpenCV webcam feed captures frames and renders FPS correctly.
* **`assets/`**: Contains sample test assets (e.g. `city_street_test.png`).
* **`requirements.txt`**: Standard python package requirements file.
* **`yolov8n.pt`**: YOLOv8 Nano weights model file (will download automatically upon first execution).
