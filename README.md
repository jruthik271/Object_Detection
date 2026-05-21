# 🎯 Real-Time Object Detection System using YOLOv8

[![Python Version](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue.svg)](https://www.python.org/)
[![YOLOv8](https://img.shields.io/badge/YOLO-v8n-brightgreen.svg)](https://github.com/ultralytics/ultralytics)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-orange.svg)](https://opencv.org/)
[![Streamlit App](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B.svg)](https://streamlit.io/)

A complete, production-grade **Real-Time Object Detection & Analytical Counting System** built using **YOLOv8** and **OpenCV**, powered by an interactive **Streamlit Web Application**. This project is designed to bridge the gap between abstract Deep Learning concepts and concrete, production-ready computer vision implementations.

---

## 📅 The 10-Day Journey Roadmap

```mermaid
graph TD
    D1[Day 1: Foundation] --> D2[Day 2: Environment Setup]
    D2 --> D3[Day 3: First Object Detection]
    D3 --> D4[Day 4: Pipeline Deep Dive]
    D4 --> D5[Day 5: Images & Videos]
    D5 --> D6[Day 6: Custom Enhancements]
    D6 --> D7[Day 7: Streamlit Web UI]
    D7 --> D8[Day 8: Professional Layout]
    D8 --> D9[Day 9: Explaining the System]
    D9 --> D10[Day 10: Final Showcase]
    
    style D1 fill:#4F46E5,stroke:#312E81,stroke-width:2px,color:#fff
    style D2 fill:#0EA5E9,stroke:#0369A1,stroke-width:2px,color:#fff
    style D3 fill:#10B981,stroke:#065F46,stroke-width:2px,color:#fff
    style D4 fill:#F59E0B,stroke:#92400E,stroke-width:2px,color:#fff
    style D5 fill:#EC4899,stroke:#9D174D,stroke-width:2px,color:#fff
    style D6 fill:#8B5CF6,stroke:#5B21B6,stroke-width:2px,color:#fff
    style D7 fill:#EF4444,stroke:#B91C1C,stroke-width:2px,color:#fff
    style D8 fill:#14B8A6,stroke:#0F766E,stroke-width:2px,color:#fff
```

| Day | Module / Topic | Core Accomplishments | Status |
| :--- | :--- | :--- | :---: |
| **Day 1** | **[Foundation](Day_01_Foundation.md)** | AI vs ML vs DL, pixels, channels, and YOLO's single-pass grid design. | ✅ Completed |
| **Day 2** | **[Python & OpenCV Setup](Day_02_Setup.md)** | isolated virtual environment (`.venv`), webcam frame read loops. | ✅ Completed |
| **Day 3** | **[First Detection](Day_03_First_Detection.md)** | Loaded `yolov8n.pt`, real-time inference loop, drawing bounding boxes. | ✅ Completed |
| **Day 4** | **[Pipeline Deep Dive](Day_04_Pipeline_Deep_Dive.md)** | Tensor layouts `(H,W,C)`, NMS filtering, bounding box coordinate math. | ✅ Completed |
| **Day 5** | **[Images & Videos](Day_05_Images_And_Videos.md)** | Batch processing stored files, VideoWriter compiler & codecs. | ✅ Completed |
| **Day 6** | **[Enhancements](Day_06_Improvements.md)** | Object counting dictionary, threshold filtering, dashboard overlay card. | ✅ Completed |
| **Day 7** | **[Streamlit Web UI](Day_07_Streamlit_UI.md)** | Interactive web app dashboard, before-after slider visualizers. | ✅ Completed |
| **Day 8** | **[Professional Formatting](Day_08_Professional.md)** | Clean repository organization, `assets/` structure, and dependencies. | ✅ Completed |
| **Day 9** | **[Master Explanations](Day_09_Master_Explanations.md)** | Deep concept interview preparation, technical walkthroughs. | ✅ Completed |
| **Day 10** | **[Final Showcase](Day_10_Final_Showcase.md)** | Demo recording, deployment options, portfolio publishing. | ✅ Completed |

---

## ⚙️ How the Pipeline Works Internally

```
      [Raw Image] ➡️ [Preprocess] ➡️ [YOLOv8 CNN] ➡️ [Bounding Boxes + Confidence]
                           │                               │
                           v                               v
      [Streamlit UI] ⬅️ [Plot Annotated] ⬅️ [NMS Algorithm] ⬅️ [Confidence Filter (conf=0.40)]
```

---

## 🛠️ Installation & Setup

1. **Clone and enter the directory**:
   ```bash
   cd Desktop/Object_Detection
   ```

2. **Initialize a virtual environment**:
   ```bash
   python -m venv .venv
   ```

3. **Activate the environment**:
   * Windows:
     ```powershell
     .venv\Scripts\Activate.ps1
     ```
   * macOS / Linux:
     ```bash
     source .venv/bin/activate
     ```

4. **Install all production dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 📂 Repository Directory Index

* **`yolo_detection.py`**: Standard real-time object detection using live webcam stream.
* **`enhanced_detection.py`**: Real-time object detection displaying custom overlay counters and analytical statistics on top of BGR frames.
* **`detect_image.py`**: Batch processor running YOLOv8 detection on static images.
* **`detect_video.py`**: Frame-by-frame compiler that runs YOLOv8 on recorded videos and outputs fully rendered `.mp4` video files.
* **`app.py`**: Interactive Streamlit web application showcasing before-and-after image visualizers and statistical metrics.
* **`assets/`**: Standard directory storing test files (e.g., `city_street_test.png`) and annotated results.

---

## 🚀 Running the Applications

### 💻 1. Launch the Streamlit Dashboard (Day 7)
Run the web application:
```bash
streamlit run app.py
```
*Upload any image and adjust the Confidence Slider in the sidebar to watch detections adjust dynamically!*

### 🎥 2. Run the Enhanced Stats Camera Feed (Day 6)
```bash
python enhanced_detection.py
```
*Click inside the webcam window and press **`q`** to close the stream.*

---

## 📊 Sample Inference Result (Day 5)

* **Test Image**: `assets/city_street_test.png`
* **Inference Speed**: **114.8 milliseconds** (Processed completely locally on CPU!)
* **Detections**:
  * 🧍 **18 Persons**
  * 🚗 **10 Cars**
  * 🚌 **5 Buses**
  * 🚦 **4 Traffic Lights**
  * 👜 **2 Handbags**

---

## 📤 Pushing to Git & Sharing with Friends

To share this project cleanly with your friend, we use **Git** and **GitHub**. Thanks to our curated `.gitignore` file, all unnecessary and heavy files (like the 6.5MB model weights `yolov8n.pt`, local `.venv`, and `__pycache__` folders) are kept out of Git.

### 1️⃣ Initialize Git and Commit Locally

Open your terminal or command prompt inside the project folder (`c:/Desktop/Object_Detection`) and run:

```bash
# 1. Initialize Git in the project directory
git init

# 2. Stage all files (only important files will be added due to .gitignore!)
git add .

# 3. Verify which files are staged (you should see only .py, .md, .gitignore, requirements.txt, and assets/city_street_test.png)
git status

# 4. Commit your files
git commit -m "Initial commit: Completed Real-Time Object Detection pipeline"
```

*Note: If `git` is not recognized, make sure to download and install it from [git-scm.com](https://git-scm.com/) first.*

### 2️⃣ Push to GitHub

1. Go to [github.com](https://github.com/) and create a new **public or private repository** named `Object_Detection`. Do **NOT** initialize it with a README, gitignore, or license (since we already have them).
2. Copy the commands under the heading **"…or push an existing repository from the command line"** and run them in your terminal:

```bash
# Rename default branch to main
git branch -M main

# Link your local repository to your remote GitHub repository
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/Object_Detection.git

# Push your code to GitHub
git push -u origin main
```

---

## 👥 How Your Friend Can Run This Project

Once your code is pushed to GitHub, your friend can run the entire project on their machine with **just 4 steps**:

1. **Clone the repository**:
   ```bash
   git clone https://github.com/YOUR_GITHUB_USERNAME/Object_Detection.git
   cd Object_Detection
   ```
2. **Setup a virtual environment**:
   ```bash
   python -m venv .venv
   ```
3. **Activate and Install Dependencies**:
   * Windows:
     ```powershell
     .venv\Scripts\Activate.ps1
     pip install -r requirements.txt
     ```
   * macOS / Linux:
     ```bash
     source .venv/bin/activate
     pip install -r requirements.txt
     ```
4. **Run the Applications**:
   * To open the premium Streamlit dashboard:
     ```bash
     streamlit run app.py
     ```
   * To run the real-time webcam detector with stats:
     ```bash
     python enhanced_detection.py
     ```

*Note: The YOLOv8 model file (`yolov8n.pt`) is **not** pushed to Git. Instead, when your friend runs `app.py` or any detection script for the first time, Ultralytics will automatically download it in 2 seconds! This keeps your Git repository incredibly clean and professional.*
