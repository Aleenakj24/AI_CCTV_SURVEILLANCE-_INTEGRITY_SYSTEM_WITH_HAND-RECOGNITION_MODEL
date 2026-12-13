
import cv2

from blur_detection import BlurDetector

# Open the external webcam
camera = cv2.VideoCapture(1, cv2.CAP_DSHOW)

detector = BlurDetector(blur_threshold=100)

if not camera.isOpened():
    print("Unable to open camera.")
    exit()

print("Camera started.")
print("Press Q to exit.")

previous_status = ""

while True:

    ret, frame = camera.read()

    if not ret:
        print("Camera feed lost!")
        break

    status, score = detector.check_blur(frame)

    # Print only when status changes
    if status != previous_status:
        print(
        f"Status: {status} | "
        f"Sharpness Score: {score:.2f}"
        )
    previous_status = status

    display_text = f"{status} | Sharpness: {score:.2f}"

    color = (0, 255, 0) if status == "SHARP" else (0, 0, 255)

    cv2.putText(
        frame,
        display_text,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        color,
        2
    )

    cv2.imshow("CCTV Blur Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
