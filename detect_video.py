# pyrefly: ignore [missing-import]
import cv2
import os
import sys
import time
# pyrefly: ignore [missing-import]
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
