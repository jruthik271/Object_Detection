# 🚀 Day 3: Your First Object Detection

Congratulations! Yesterday you successfully ran your live webcam feed using OpenCV. Today is the day we add the AI brain—**YOLOv8**!

By the end of today, you will have a live computer vision application that recognizes you, your phone, bottles, keyboards, and 76 other objects in real-time.

---

## 🧠 1. How YOLO Integrates with OpenCV

Remember our infinite webcam loop from yesterday? Today, we are inserting the YOLO model directly into that loop.

```
                  ┌────────────────────────┐
                  │ 1. Capture Camera Frame│
                  └───────────┬────────────┘
                              │ (Raw Image Matrix)
                              v
                  ┌────────────────────────┐
                  │   2. Send to YOLO      │ ⚡ NEW STEP!
                  └───────────┬────────────┘
                              │ (Find boxes, labels, confidence)
                              v
                  ┌────────────────────────┐
                  │   3. Draw Predictions  │ ⚡ NEW STEP!
                  └───────────┬────────────┘
                              │ (Box + Label drawn on frame)
                              v
                  ┌────────────────────────┐
                  │  4. Display Frame Live │
                  └────────────────────────┘
```

---

## ⚡ 2. The Pretrained Model: `yolov8n.pt`

We will be using **YOLOv8 Nano** (`yolov8n.pt`).
* **Why Nano?** It is the smallest and fastest model in the YOLOv8 family. It runs extremely fast on standard laptops without requiring a heavy graphics card (GPU).
* **COCO Dataset**: This model is pretrained on the **COCO (Common Objects in Context)** dataset, which contains 80 daily objects like:
  * `person`, `bicycle`, `car`, `dog`, `cat`, `backpack`, `umbrella`, `handbag`, `tie`, `suitcase`, `frisbee`, `skis`, `sports ball`, `kite`, `baseball bat`, `bottle`, `wine glass`, `cup`, `fork`, `knife`, `spoon`, `bowl`, `banana`, `apple`, `sandwich`, `orange`, `broccoli`, `carrot`, `hot dog`, `pizza`, `donut`, `cake`, `chair`, `couch`, `potted plant`, `bed`, `dining table`, `toilet`, `tv`, `laptop`, `mouse`, `remote`, `keyboard`, `cell phone`, `microwave`, `oven`, `toaster`, `sink`, `refrigerator`, `book`, `clock`, `vase`, `scissors`, `teddy bear`, `hair drier`, `toothbrush`...

---

## 📄 3. The Object Detection Code (`yolo_detection.py`)

Create a file named `yolo_detection.py` and paste the following clean, commented code:

```python
import cv2
import time
from ultralytics import YOLO

def main():
    # 1. Load the pretrained YOLOv8 Nano model
    # The first time you run this, it will automatically download 'yolov8n.pt' (~6MB) from Ultralytics servers
    print("[INFO] Loading YOLOv8 model...")
    model = YOLO("yolov8n.pt")
    print("[SUCCESS] Model loaded successfully!")

    # 2. Initialize the webcam
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("[ERROR] Could not open webcam.")
        return

    prev_time = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[ERROR] Failed to grab frame.")
            break

        # 3. Run YOLOv8 Inference on the frame
        # stream=True processes the frames as a generator, which optimizes memory usage
        results = model(frame, stream=True)

        # 4. Draw bounding boxes and labels on the frame
        # results contains the detections. We loop over them to get the annotated frame.
        for r in results:
            # .plot() is a convenient built-in YOLO method that draws the bounding boxes,
            # class labels, and confidence scores onto the frame automatically!
            frame = r.plot()

        # 5. Calculate and display FPS
        current_time = time.time()
        fps = 1 / (current_time - prev_time) if prev_time != 0 else 0
        prev_time = current_time
        
        cv2.putText(frame, f"FPS: {int(fps)}", (20, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        # 6. Display the frame
        cv2.imshow("YOLOv8 Real-Time Detection", frame)

        # Press 'q' to exit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Clean up
    cap.release()
    cv2.destroyAllWindows()
    print("[INFO] Detection stopped successfully.")

if __name__ == "__main__":
    main()
```

---

## 🎯 Day 3 Verification Checklist
* [ ] Run `yolo_detection.py` using your virtual environment.
* [ ] Check the console to see the automatic download of `yolov8n.pt` (~6.2 MB).
* [ ] Wave at the camera and verify if it draws a bounding box labeled **"person"** with a confidence score (e.g., `0.91` or `91%`).
* [ ] Hold up your phone, a coffee mug, or show a chair, and see if it correctly classifies them!

Let's write this script and run it together to experience your very first working computer vision AI system!
