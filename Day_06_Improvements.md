# 📈 Day 6: System Improvements & Custom Enhancements

Look at your Day 5 results! In a single image, your AI successfully detected:
* **18 persons**
* **10 cars**
* **5 buses**
* **4 traffic lights**
* **2 handbags**
* ... all in just **114 milliseconds**! 🚀

Now, let's take our system to a professional level. Instead of just displaying standard bounding boxes, we will customize the behavior. Today we learn:
1. **Class Filtering**: Detecting *only* specific objects (e.g., counting cars or monitoring people, ignoring handbags).
2. **Custom Confidence Filtering**: Adjusting thresholds to reduce false detections.
3. **Real-time Object Counting**: Drawing a beautiful custom dashboard displaying counts of specific objects.

---

## 🛠️ 1. Key Customizations in YOLOv8

The `model()` call in Ultralytics is extremely flexible. We can customize its behavior by passing specific parameters:

### A. Confidence Threshold (`conf`)
Filter out detections that have low confidence scores.
```python
# Only keep objects YOLO is at least 60% sure about
results = model(frame, conf=0.60)
```

### B. Class Filtering (`classes`)
You can pass a list of class IDs to tell YOLO to only look for those specific objects. Refer to these common class IDs from the COCO dataset:
* `0`: `person`
* `2`: `car`
* `3`: `motorcycle`
* `5`: `bus`
* `7`: `truck`
* `15`: `cat`
* `16`: `dog`

```python
# Only detect people (0) and cars (2)
results = model(frame, classes=[0, 2])
```

---

## 📄 2. Enhanced Real-Time Counter Script (`enhanced_detection.py`)

Let's write a new, premium script that counts objects and draws a clean statistics dashboard on the frame!

Create a file named `enhanced_detection.py` and paste the following code:

```python
# pyrefly: ignore [missing-import]
import cv2
import time
from ultralytics import YOLO

def main():
    # 1. Load the model
    print("[INFO] Loading YOLOv8 model...")
    model = YOLO("yolov8n.pt")
    
    # 2. Get class names dictionary (maps ID to label, e.g., 0 -> 'person')
    class_names = model.names

    # 3. Open webcam
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("[ERROR] Could not open webcam.")
        return

    prev_time = 0

    print("[SUCCESS] Enhanced detection running! Press 'q' to exit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # 4. Run inference with custom parameters
        # conf=0.50: Filter out predictions below 50% confidence
        # stream=True: Optimize memory usage
        results = model(frame, conf=0.50, stream=True)

        # Dictionary to store the count of detected objects in this frame
        counts = {}

        for r in results:
            # Get the predicted boxes
            boxes = r.boxes
            
            for box in boxes:
                # Get the class ID of the detection
                cls_id = int(box.cls[0])
                label = class_names[cls_id]
                
                # Increment the count of this object type
                counts[label] = counts.get(label, 0) + 1

                # Get coordinates for drawing
                # box.xyxy returns a tensor containing coordinates: [x1, y1, x2, y2]
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                conf = float(box.conf[0])

                # Draw a custom bounding box (Cyan color, thickness 2)
                cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 255, 0), 2)

                # Draw custom clean text label (Label + Conf %)
                text = f"{label} {conf:.0%}"
                cv2.putText(frame, text, (x1, max(y1 - 10, 20)), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1, cv2.LINE_AA)

        # 5. Draw a beautiful Statistics Dashboard overlay on the top-left
        # Background dark overlay card for premium look
        cv2.rectangle(frame, (10, 10), (220, 150), (0, 0, 0), -1) # Solid black rectangle
        
        # Add semi-transparency to the overlay
        # alpha = 0.6
        # frame = cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0)

        # Draw Stats Title
        cv2.putText(frame, "📊 DETECTED OBJECTS", (20, 35), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1, cv2.LINE_AA)
        
        # Draw counts row-by-row
        y_pos = 60
        if not counts:
            cv2.putText(frame, "No objects detected", (20, y_pos), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1, cv2.LINE_AA)
        else:
            for obj_label, obj_count in counts.items():
                stat_text = f"• {obj_label.capitalize()}: {obj_count}"
                cv2.putText(frame, stat_text, (20, y_pos), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
                y_pos += 25
                if y_pos > 140: # Max height inside dashboard card
                    break

        # 6. Calculate FPS and display
        current_time = time.time()
        fps = 1 / (current_time - prev_time) if prev_time != 0 else 0
        prev_time = current_time
        cv2.putText(frame, f"FPS: {int(fps)}", (20, 180), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1, cv2.LINE_AA)

        # 7. Display the window
        cv2.imshow("Enhanced Real-Time Counter", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    print("[INFO] Enhanced detection stopped.")

if __name__ == "__main__":
    main()
```

---

## 🎯 Day 6 Verification Checklist
* [ ] Create `enhanced_detection.py` inside your project directory.
* [ ] Run it and verify that you see the dark **📊 DETECTED OBJECTS** stats card in the top-left corner.
* [ ] Wave your hand/phone and see if the counter increments and lists the objects dynamically inside the dashboard.
* [ ] Observe how much cleaner the UI looks without raw overlapping boxes!

Let's save this file and try running our custom counting dashboard together!
