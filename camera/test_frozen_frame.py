
import cv2

from frozen_frame_detection import FrozenFrameDetector

camera = cv2.VideoCapture(1, cv2.CAP_DSHOW)

detector = FrozenFrameDetector()

if not camera.isOpened():
    print("Unable to open camera.")
    exit()

print("Camera started.")
print("Test by keeping the scene still, covering the camera,")
print("and moving your hand. Press Q to exit.")

previous_status = ""

while True:

    ret, frame = camera.read()

    if not ret:
        print("Camera feed lost!")
        break

    status = detector.check_frame(frame)

    # Print only when status changes
    if status != previous_status:
        print("Status:", status)
        previous_status = status

    color = (0, 255, 0)

    if status == "POSSIBLE_OBSTRUCTION":
        color = (0, 0, 255)

    elif status == "POSSIBLE_FROZEN":
        color = (0, 165, 255)

    cv2.putText(
        frame,
        status,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        color,
        2
    )

    cv2.imshow("CCTV Integrity Test", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
