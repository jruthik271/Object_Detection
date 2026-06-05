# pyrefly: ignore [missing-import]
import cv2
import time
# pyrefly: ignore [missing-import]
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
