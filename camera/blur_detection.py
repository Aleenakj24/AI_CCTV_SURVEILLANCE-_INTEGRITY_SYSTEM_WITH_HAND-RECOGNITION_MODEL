
import cv2
from collections import deque


class BlurDetector:

    def __init__(
        self,
        blur_threshold=100,
        window_size=10
    ):

        self.blur_threshold = blur_threshold
        self.scores = deque(maxlen=window_size)

        self.current_status = "CHECKING"

    def check_blur(self, frame):

        # Convert frame to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Calculate Laplacian variance
        laplacian = cv2.Laplacian(gray, cv2.CV_64F)

        sharpness_score = laplacian.var()

        # Store recent scores
        self.scores.append(sharpness_score)

        # Wait until enough frames are collected
        if len(self.scores) < self.scores.maxlen:
            return "CHECKING", sharpness_score

        # Calculate average sharpness
        average_score = sum(self.scores) / len(self.scores)

        # Classify using the average
        if average_score < self.blur_threshold:
            self.current_status = "POSSIBLE_BLUR"
        else:
            self.current_status = "SHARP"

        return self.current_status, average_score
