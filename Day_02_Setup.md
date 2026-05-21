# 🛠️ Day 2: Python & Environment Setup

Welcome to Day 2! Today, we are setting up our workbench and testing our camera feed. 

Before we inject the AI model (YOLO), we must understand how a computer captures, reads, and displays video frames in real-time.

---

## ⚙️ 1. What Are We Installing?

We need three main tools to build this project:
1. **Python Virtual Environment (`.venv`)**: A private container for our project so we don't mess up other Python projects on your system.
2. **OpenCV (`opencv-python`)**: The industry standard library for computer vision. It connects to your camera, grabs images, and displays them.
3. **Ultralytics (`ultralytics`)**: The official library containing YOLOv8.

---

## 🎥 2. How Does OpenCV Read Video?

A video is not actually a single file or a stream; it is just a series of images (frames) shown very quickly in sequence.

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   Frame 1    │ ➡️  │   Frame 2    │ ➡️  │   Frame 3    │  ... (30 times/sec)
│   (Image)    │     │   (Image)    │     │   (Image)    │
└──────────────┘     └──────────────┘     └──────────────┘
```

To display a webcam feed, our Python script needs to do this in an infinite loop:
1. **Grab** a frame from the webcam.
2. **Process** the frame (in Day 3, this is where YOLO will look at it).
3. **Show** the frame in a window.
4. **Wait** a split second, then repeat.

---

## 💻 3. Step-by-Step Setup

Let's do this the professional way using a Python **Virtual Environment**. 

### Step A: Create the Virtual Environment
Run this in your terminal inside the project directory:
```powershell
python -m venv .venv
```
This creates a folder named `.venv` containing a clean, isolated copy of Python.

### Step B: Activate the Virtual Environment
Activate it so that any packages we install only go inside this project:
```powershell
.venv\Scripts\Activate.ps1
```
*(You will see `(.venv)` appear in front of your terminal command prompt!)*

### Step C: Install the Libraries
Now, install OpenCV and Ultralytics YOLO:
```powershell
pip install opencv-python ultralytics
```

---

## 📄 4. The Webcam Code (`webcam_test.py`)

Here is our test script. Create a file named `webcam_test.py` and paste the following code:

```python
import cv2
import time

def main():
    # 1. Initialize the webcam. '0' is usually the default built-in webcam.
    # If you have an external webcam, you might need to change 0 to 1 or 2.
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("❌ Error: Could not open the webcam. Please check connection/permissions.")
        return

    print("✅ Webcam successfully opened! Press 'q' on your keyboard to exit.")

    prev_time = 0

    while True:
        # 2. Capture frame-by-frame
        # 'ret' is a boolean (True/False) telling us if the frame was successfully read
        # 'frame' is the actual image matrix
        ret, frame = cap.read()

        if not ret:
            print("❌ Failed to grab frame. Exiting...")
            break

        # 3. Calculate Frames Per Second (FPS)
        current_time = time.time()
        fps = 1 / (current_time - prev_time) if prev_time != 0 else 0
        prev_time = current_time

        # 4. Draw the FPS on the frame
        # cv2.putText(image, text, position, font, scale, color, thickness)
        cv2.putText(frame, f"FPS: {int(fps)}", (20, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        # 5. Display the resulting frame in a window named 'Webcam Feed'
        cv2.imshow("Webcam Feed", frame)

        # 6. Exit loop if 'q' key is pressed
        # cv2.waitKey(1) waits for 1 millisecond and checks for key presses
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # 7. Clean up and release the camera resources
    cap.release()
    cv2.destroyAllWindows()
    print("👋 Webcam feed stopped successfully.")

if __name__ == "__main__":
    main()
```

---

## 🎯 Day 2 Verification Checklist
* [ ] Virtual environment created and activated.
* [ ] Packages successfully installed.
* [ ] Script runs, displaying your camera feed.
* [ ] The green **FPS counter** changes dynamically in the top-left corner.
* [ ] Pressing **'q'** exits the program clean.

Let's execute the environment setup commands and write the `webcam_test.py` script so we can try it out together!
