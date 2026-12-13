
import cv2
import time


class FrozenFrameDetector:

    def __init__(
        self,
        brightness_threshold=25,
        uniformity_threshold=15,
        freeze_threshold=0.05,
        obstruction_duration=2,
        freeze_duration=5
    ):

        self.brightness_threshold = brightness_threshold
        self.uniformity_threshold = uniformity_threshold
        self.freeze_threshold = freeze_threshold

        self.obstruction_duration = obstruction_duration
        self.freeze_duration = freeze_duration

        self.previous_frame = None

        self.obstruction_start = None
        self.freeze_start = None

    def check_frame(self, frame):

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Calculate image brightness and variation
        mean_brightness = gray.mean()
        image_std = gray.std()

        current_time = time.time()

        # 1. Check for possible camera obstruction
        if (
            mean_brightness < self.brightness_threshold
            and image_std < self.uniformity_threshold
        ):

            if self.obstruction_start is None:
                self.obstruction_start = current_time

            if (
                current_time - self.obstruction_start
                >= self.obstruction_duration
            ):
                return "POSSIBLE_OBSTRUCTION"

        else:
            self.obstruction_start = None

        # 2. Compare consecutive frames
        if self.previous_frame is None:
            self.previous_frame = gray.copy()
            return "NORMAL"

        difference = cv2.absdiff(self.previous_frame, gray)
        mean_difference = difference.mean()

        self.previous_frame = gray.copy()

        # 3. Check for almost exactly identical frames
        if mean_difference <= self.freeze_threshold:

            if self.freeze_start is None:
                self.freeze_start = current_time

            if current_time - self.freeze_start >= self.freeze_duration:
                return "POSSIBLE_FROZEN"

        else:
            self.freeze_start = None

        # 4. Frames are changing normally
        if mean_difference > self.freeze_threshold:
            return "NORMAL"

        return "NO_SCENE_CHANGE"
