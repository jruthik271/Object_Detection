# 🖼️ Day 5: Working with Images and Videos

Welcome to Day 5! So far, you've run YOLOv8 on your live webcam. Today, we are taking our computer vision engine and adapting it to process **stored files** instead of live streams:
1. **Still Photos**: Read an image, run AI, and save the result as a new image file.
2. **Recorded Videos**: Read a video frame-by-frame, run AI, and export a fully processed video file with drawn bounding boxes.

---

## 💾 1. The Video Exporting Pipeline

Exporting a video in OpenCV is like creating a flipbook. 
* We open an **Input Video Reader** (`cv2.VideoCapture("input.mp4")`).
* We set up an **Output Video Writer** (`cv2.VideoWriter`) with a specific **Codec** (compression format), frame size, and target frame rate (FPS).
* In our loop, we read a frame, process it with YOLO, and then **write** the annotated frame to the writer.

```
┌──────────────────┐      ┌──────────────┐      ┌──────────────────┐
│   Input Video    │ ➡️   │  YOLOv8 AI   │ ➡️   │   Output Video   │
│ (Read frame `i`) │      │ (Detect & Plot)│    │ (Write frame `i`)│
└──────────────────┘      └──────────────┘      └──────────────────┘
```

---

## 🖼️ 2. Image Processing Script (`detect_image.py`)

Create a script named `detect_image.py`. This script will process a single image and save the annotated result:

```python
# pyrefly: ignore [missing-import]
import cv2
import os
import sys
from ultralytics import YOLO

def main():
    # 1. Check if user provided an image path
    if len(sys.argv) < 2:
        print("[ERROR] Please provide an image path.")
        print("Usage: python detect_image.py <path_to_image>")
        return

    img_path = sys.argv[1]

    if not os.path.exists(img_path):
        print(f"[ERROR] File '{img_path}' does not exist.")
        return

    # 2. Load the YOLO model
    print("[INFO] Loading YOLOv8 Nano model...")
    model = YOLO("yolov8n.pt")

    # 3. Read the image using OpenCV
    print(f"[INFO] Reading '{img_path}'...")
    image = cv2.imread(img_path)

    # 4. Run YOLO Inference
    print("[INFO] Running object detection...")
    results = model(image)

    # 5. Plot the boxes
    # Since we are processing a single image, we can just grab the first item in results
    annotated_image = results[0].plot()

    # 6. Save the output image
    output_path = "output_" + os.path.basename(img_path)
    cv2.imwrite(output_path, annotated_image)
    print(f"[SUCCESS] Annotated image saved to: {output_path}")

    # 7. Display the image in a window (Press any key to close)
    cv2.imshow("Object Detection Result", annotated_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
```

---

## 🎥 3. Video Processing Script (`detect_video.py`)

Create a script named `detect_video.py`. This script reads a video file, detects objects in every frame, and exports a new video:

```python
# pyrefly: ignore [missing-import]
import cv2
import os
import sys
import time
from ultralytics import YOLO

def main():
    if len(sys.argv) < 2:
        print("[ERROR] Please provide a video path.")
        print("Usage: python detect_video.py <path_to_video>")
        return

    video_path = sys.argv[1]

    if not os.path.exists(video_path):
        print(f"[ERROR] File '{video_path}' does not exist.")
        return

    # 1. Load YOLO model
    print("[INFO] Loading YOLOv8 model...")
    model = YOLO("yolov8n.pt")

    # 2. Initialize input video capture
    cap = cv2.VideoCapture(video_path)
    
    # 3. Read video properties
    width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps    = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    print(f"[INFO] Video resolution: {width}x{height} | FPS: {fps:.2f} | Total Frames: {total_frames}")

    # 4. Initialize output video writer
    # We use the MP4V codec which is standard and compatible with .mp4 files
    output_path = "output_" + os.path.basename(video_path)
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    print(f"[INFO] Processing video. Saving output to: {output_path}")

    frame_count = 0
    start_time = time.time()

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1

        # Run YOLO inference
        # verbose=False prevents the terminal from getting flooded with logs for every single frame
        results = model(frame, verbose=False)

        # Plot boxes
        annotated_frame = results[0].plot()

        # Write the annotated frame to our output video file
        out.write(annotated_frame)

        # Print progress every 30 frames
        if frame_count % 30 == 0 or frame_count == total_frames:
            pct = (frame_count / total_frames) * 100
            print(f"[INFO] Processed {frame_count}/{total_frames} frames ({pct:.1f}%)")

    # Clean up resources
    cap.release()
    out.release()
    
    elapsed = time.time() - start_time
    print(f"[SUCCESS] Finished processing!")
    print(f"[INFO] Total time: {elapsed:.2f} seconds | Average Speed: {elapsed/frame_count*1000:.1f}ms per frame")

if __name__ == "__main__":
    main()
```

---

## 🎯 Day 5 Verification Checklist
* [ ] Create `detect_image.py` and `detect_video.py`.
* [ ] Place any image file (e.g., `dog.jpg`) in the folder and run:
  ```powershell
  .venv\Scripts\python.exe detect_image.py dog.jpg
  ```
* [ ] Verify that a window opens displaying the detections and a new file `output_dog.jpg` is generated.
* [ ] Run the video script on a short `.mp4` video and verify that a fully processed, high-quality output video is created.

Let's prepare these files in the workspace so you are fully geared to run detections on all media!
