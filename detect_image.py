# pyrefly: ignore [missing-import]
import cv2
import os
import sys
# pyrefly: ignore [missing-import]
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
