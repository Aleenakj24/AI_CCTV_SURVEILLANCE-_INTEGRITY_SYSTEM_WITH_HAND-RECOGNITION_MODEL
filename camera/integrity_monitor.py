
import cv2

from camera_manager import CameraManager
from blur_detection import BlurDetector
from frozen_frame_detection import FrozenFrameDetector


def main():

    # 1. Initialise all components
    manager = CameraManager()
    blur_detector = BlurDetector()
    frozen_detector = FrozenFrameDetector()

    # 2. Detect available cameras
    available = manager.detect_cameras()

    if not available:
        print("No working cameras found.")
        return

    print("\nAvailable cameras:")

    for index in available:
        print(f"Camera {index}")

    # 3. Select camera
    while True:
        try:
            selected = int(input("\nEnter camera index: "))

            if selected in available:
                break

            print("Invalid selection.")

        except ValueError:
            print("Enter a valid number.")

    manager.camera_index = selected

    if not manager.start_camera():
        return

    print("\nCamera integrity monitoring started.")
    print("Press Q to exit.")

    try:

        # 4. Process camera frames
        while True:

            ret, frame = manager.read_frame()

            if not ret:

                print("Camera feed lost!")

                manager.reconnect_camera()

                # Continue after successful reconnection
                continue

            # 5. Run blur detection
            blur_status, sharpness_score = (
                blur_detector.check_blur(frame)
            )

            # 6. Run frozen-frame and obstruction detection
            frame_status = frozen_detector.check_frame(frame)

            # 7. Display individual detector results
            cv2.putText(
                frame,
                f"Blur: {blur_status}",
                (20, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"Sharpness: {sharpness_score:.2f}",
                (20, 60),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2
            )

            cv2.putText(
                frame,
                f"Frame: {frame_status}",
                (20, 90),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 0, 255),
                2
            )

            # 8. Determine combined status
            if frame_status == "POSSIBLE_OBSTRUCTION":
                combined_status = "POSSIBLE OBSTRUCTION"

            elif frame_status == "POSSIBLE_FROZEN":
                combined_status = "POSSIBLE FROZEN FEED"

            elif blur_status == "POSSIBLE_BLUR":
                combined_status = "POSSIBLE BLUR"

            elif blur_status == "CHECKING":
                combined_status = "INITIALISING"

            elif frame_status == "NO_SCENE_CHANGE":
                combined_status = "NO SCENE CHANGE"

            else:
                combined_status = "CAMERA NORMAL"

            cv2.putText(
                frame,
                f"Overall: {combined_status}",
                (20, 130),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 255),
                2
            )

            # 9. Display live feed
            cv2.imshow("CCTV Integrity Monitor", frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    except KeyboardInterrupt:
        print("\nMonitoring interrupted.")

    finally:
        manager.release_camera()
        cv2.destroyAllWindows()
        print("Integrity monitoring stopped.")


if __name__ == "__main__":
    main()
