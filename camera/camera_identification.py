
import cv2

for index in range(5):

    cap = cv2.VideoCapture(index, cv2.CAP_DSHOW)

    if cap.isOpened():

        ret, frame = cap.read()

        if ret:
            print(f"Camera {index}: Working")
            print("Resolution:", frame.shape[1], "x", frame.shape[0])

            cv2.imshow(f"Camera {index}", frame)

            print(f"Showing Camera {index}. Press any key to continue.")
            cv2.waitKey(0)

        cap.release()

cv2.destroyAllWindows()
