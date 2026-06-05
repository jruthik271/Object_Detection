# pyrefly: ignore [missing-import]
import cv2
import time

def main():
    # 1. Initialize the webcam. '0' is usually the default built-in webcam.
    # If you have an external webcam, you might need to change 0 to 1 or 2.
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("[ERROR] Could not open the webcam. Please check connection/permissions.")
        return

    print("[SUCCESS] Webcam successfully opened! Press 'q' on your keyboard to exit.")

    prev_time = 0

    while True:
        # 2. Capture frame-by-frame
        # 'ret' is a boolean (True/False) telling us if the frame was successfully read
        # 'frame' is the actual image matrix
        ret, frame = cap.read()

        if not ret:
            print("[ERROR] Failed to grab frame. Exiting...")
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
    print("[INFO] Webcam feed stopped successfully.")

if __name__ == "__main__":
    main()
