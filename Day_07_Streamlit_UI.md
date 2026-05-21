# 🌐 Day 7: Creating a Web UI with Streamlit

Welcome to Day 7! Today, we are taking our terminal-based AI system and wrapping it in a **professional web-based interface**. 

Since we want to showcase this project to other people, a command-line script isn't enough. We need a beautiful dashboard where users can upload their own images, see detections live, slide a controller to change confidence thresholds, and inspect statistics.

---

## 🎨 1. What is Streamlit?

**Streamlit** is a modern, high-performance Python framework that lets you build stunning web apps for machine learning in just a few lines of code. No HTML, CSS, or Javascript required!

Our AI dashboard will feature:
1. **Sidebar Controls**: A confidence threshold slider and a dropdown to select between image and video detection modes.
2. **Interactive File Uploader**: An upload area to drop any `.jpg`, `.jpeg`, or `.png` image.
3. **Before & After Visualizer**: A side-by-side comparison of the original image and the YOLOv8 annotated result.
4. **Interactive Stats Table**: A clean data table counting each detected object.

---

## 💻 2. Installing Streamlit
Run this command in your activated virtual environment terminal:
```powershell
.venv\Scripts\pip.exe install streamlit
```

---

## 📄 3. The Web Application Code (`app.py`)

Create a file named `app.py` in your project folder and paste this clean, interactive code:

```python
# pyrefly: ignore [missing-import]
import streamlit as st
import cv2
import numpy as np
from PIL import Image
from ultralytics import YOLO

# 1. Set Page Configuration for premium design
st.set_page_config(
    page_title="AI Object Detection Dashboard",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom premium styling using markdown
st.markdown("""
    <style>
    .main-title {
        font-size: 2.8rem;
        font-weight: 800;
        color: #0EA5E9;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .subtitle {
        font-size: 1.2rem;
        color: #94A3B8;
        text-align: center;
        margin-bottom: 2.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# 2. Main Title and Intro
st.markdown("<div class='main-title'>🎯 YOLOv8 Object Detection Hub</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Upload an image, adjust the confidence slider, and let the AI extract real-time insights!</div>", unsafe_allow_html=True)

# 3. Load YOLOv8 Model (cached so it only loads ONCE)
@st.cache_resource
def load_yolo_model():
    return YOLO("yolov8n.pt")

try:
    model = load_yolo_model()
    class_names = model.names
except Exception as e:
    st.error(f"Error loading YOLO model: {e}")

# 4. Sidebar Controls
st.sidebar.image("https://ultralytics.com/assets/images/yolov8-logo.svg", width=150)
st.sidebar.markdown("---")
st.sidebar.header("⚙️ Configuration")

# Slider to adjust confidence dynamically
conf_threshold = st.sidebar.slider(
    "Confidence Threshold",
    min_value=0.10,
    max_value=1.00,
    value=0.40,
    step=0.05,
    help="Detections below this confidence will be ignored."
)

st.sidebar.markdown("---")
st.sidebar.info(
    "**Day 7 Milestone**\n\n"
    "This web app processes images completely locally inside your virtual environment."
)

# 5. Image Upload Mode
uploaded_file = st.file_uploader("📷 Choose an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Read the uploaded image using PIL
    input_image = Image.open(uploaded_file)
    
    # Convert PIL Image to OpenCV BGR format for YOLO
    img_array = np.array(input_image)
    # PIL loads as RGB, OpenCV uses BGR, so we convert RGB to BGR
    img_cv = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)

    # Place spinner while running model
    with st.spinner("AI is analyzing the pixels..."):
        # Run YOLO inference
        results = model(img_cv, conf=conf_threshold)
        
        # Extract detections for custom counts
        counts = {}
        for r in results:
            for box in r.boxes:
                cls_id = int(box.cls[0])
                label = class_names[cls_id]
                counts[label] = counts.get(label, 0) + 1

        # Plot bounding boxes on the image
        # .plot() returns BGR image, we convert back to RGB for Streamlit display
        annotated_img_bgr = results[0].plot()
        annotated_img_rgb = cv2.cvtColor(annotated_img_bgr, cv2.COLOR_BGR2RGB)

    # 6. Display Results
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📸 Original Image")
        st.image(input_image, use_container_width=True)
        
    with col2:
        st.subheader("⚡ Detections")
        st.image(annotated_img_rgb, use_container_width=True)

    # 7. Statistics Section
    st.markdown("---")
    st.subheader("📊 Extraction Summary")
    
    if not counts:
        st.warning("No objects detected above the selected confidence threshold.")
    else:
        # Display detected objects as beautiful colored metrics
        metric_cols = st.columns(min(len(counts), 5))
        for idx, (obj_label, obj_count) in enumerate(counts.items()):
            col_idx = idx % 5
            with metric_cols[col_idx]:
                st.metric(label=obj_label.upper(), value=obj_count)

        # Show detailed table in expander
        with st.expander("🔍 View Raw Statistics"):
            # Format counts for table view
            stats_data = [{"Object": k.capitalize(), "Count": v} for k, v in counts.items()]
            st.table(stats_data)
else:
    # Beautiful welcome notice when no image is uploaded
    st.info("💡 Please upload an image above to start object detection.")
```

---

## 🎯 Day 7 Verification Checklist
* [ ] Install `streamlit` inside your environment.
* [ ] Create `app.py` in your workspace.
* [ ] Launch the server by running:
  ```powershell
  .venv\Scripts\streamlit.exe run app.py
  ```
* [ ] Upload `city_street_test.png` or any other image and adjust the **Confidence Threshold slider** in the sidebar. Watch the detections update dynamically!

Let's write this script and run the streamlit server so you can experience your fully-featured web application dashboard!
