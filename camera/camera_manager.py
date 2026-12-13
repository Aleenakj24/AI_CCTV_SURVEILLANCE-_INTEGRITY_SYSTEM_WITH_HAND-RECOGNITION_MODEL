
import cv2
import time


class CameraManager:

    def __init__(self, camera_index=None):
        self.camera_index = camera_index
        self.cap = None
        self.connected = False

    def detect_cameras(self, max_cameras=5):
        """Detect available cameras."""

        available_cameras = []

        print("Scanning for cameras...")

        for index in range(max_cameras):

            camera = cv2.VideoCapture(index, cv2.CAP_DSHOW)

            if camera.isOpened():
                ret, frame = camera.read()

                if ret and frame is not None:
                    available_cameras.append(index)
                    print(f"Camera found at index {index}")

            camera.release()

        print("Available cameras:", available_cameras)

        return available_cameras

    def start_camera(self):
        """Start the selected camera."""

        if self.camera_index is None:

            available = self.detect_cameras()

            if not available:
                print("No working cameras found.")
                return False

            self.camera_index = available[0]

        self.cap = cv2.VideoCapture(
            self.camera_index, cv2.CAP_DSHOW
        )

        if self.cap.isOpened():
            self.connected = True
            print(f"Camera {self.camera_index} started.")
            return True

        print("Unable to start camera.")
        return False

    def read_frame(self):
        """Read a frame from the camera."""

        if self.cap is None or not self.cap.isOpened():
            self.connected = False
            return False, None

        ret, frame = self.cap.read()

        if not ret or frame is None:
            self.connected = False
            print("WARNING: Camera feed lost!")
            return False, None

        self.connected = True
        return True, frame

    def reconnect_camera(self):
        """Keep trying until the camera becomes available."""

        print("Camera disconnected. Waiting for reconnection...")

        if self.cap is not None:
            self.cap.release()
            self.cap = None

        self.connected = False

        while True:

            print("Checking camera connection...")

            camera = cv2.VideoCapture(
                self.camera_index, cv2.CAP_DSHOW
            )

            if camera.isOpened():

                ret, frame = camera.read()

                if ret and frame is not None:

                    self.cap = camera
                    self.connected = True

                    print("Camera reconnected successfully!")
                    return True

            camera.release()
            time.sleep(3)

    def release_camera(self):
        """Release camera resources."""

        if self.cap is not None:
            self.cap.release()
            self.cap = None

        self.connected = False
        print("Camera released.")


# Camera selection and testing

if __name__ == "__main__":

    manager = CameraManager()

    available = manager.detect_cameras()

    if not available:
        print("No working cameras found.")
        exit()

    print("\nAvailable cameras:")

    for index in available:
        print(f"Camera {index}")

    while True:
        try:
            selected = int(input("\nEnter camera index: "))

            if selected in available:
                break

            print("Invalid selection.")

        except ValueError:
            print("Enter a valid number.")

    camera = CameraManager(camera_index=selected)

    if camera.start_camera():

        print("Press Q to exit.")

        while True:

            ret, frame = camera.read_frame()

            if not ret:
                camera.reconnect_camera()
                continue

            cv2.imshow("CCTV Camera Feed", frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        camera.release_camera()
        cv2.destroyAllWindows()
