"""Face detection using OpenCV's built-in Haar cascade.

No extra packages are required beyond opencv-python, so the project runs on
a stock Python install. The detector returns the single largest face box per
frame, which keeps the demo deterministic and the serial output stable.
"""
import os
import cv2

import config


class FaceDetector:
    def __init__(self):
        xml = os.path.join(cv2.data.haarcascades, "haarcascade_frontalface_default.xml")
        self._cascade = cv2.CascadeClassifier(xml)
        if self._cascade.empty():
            raise RuntimeError("Failed to load Haar cascade xml: " + xml)

    def detect(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        boxes = self._cascade.detectMultiScale(
            gray,
            scaleFactor=config.DETECT_SCALE_FACTOR,
            minNeighbors=config.DETECT_MIN_NEIGHBORS,
            minSize=config.DETECT_MIN_SIZE,
        )
        if len(boxes) == 0:
            return None
        # pick the largest face -> the person closest to the camera
        areas = [w * h for (x, y, w, h) in boxes]
        return boxes[int(max(range(len(boxes)), key=lambda i: areas[i]))]

    @staticmethod
    def crop(frame, box):
        x, y, w, h = box
        return frame[y:y + h, x:x + w]
