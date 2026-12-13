import cv2

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Unable to open camera")
    exit()

print("Camera started successfully. Press Q to exit.")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Unable to receive frames")
        break

    cv2.imshow("CCTV Camera Test", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()