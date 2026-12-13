import cv2

available_cameras = []

for index in range(10):
    cap = cv2.VideoCapture(index, cv2.CAP_DSHOW)

    if cap.isOpened():
        ret, frame = cap.read()

        if ret:
            available_cameras.append(index)
            print(f"Camera available at index: {index}")

    cap.release()

print("Available cameras:", available_cameras)