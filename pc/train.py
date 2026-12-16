"""Capture reference face images for one person.

Usage:
    python train.py person1
    python train.py person2
    python train.py person3

It opens the camera, detects the largest face and saves N samples into
data/faces/. Press 's' to start capturing, 'q' to quit. The recogniser is
built fresh from these images every time main.py starts.
"""
import sys
import os
import time
import cv2

import config
from face_detector import FaceDetector


def main(name):
    os.makedirs(config.FACES_DIR, exist_ok=True)
    detector = FaceDetector()
    cap = cv2.VideoCapture(config.CAMERA_INDEX)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.FRAME_HEIGHT)

    capturing = False
    saved = 0
    window = "Train " + name

    while True:
        ok, frame = cap.read()
        if not ok:
            break
        box = detector.detect(frame)
        if box is not None:
            x, y, w, h = box
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            if capturing and saved < config.REFERENCE_SAMPLES_PER_PERSON:
                face = detector.crop(frame, box)
                path = os.path.join(config.FACES_DIR,
                                    f"{name}_{saved:02d}.png")
                cv2.imwrite(path, face)
                saved += 1
                print("saved", path)
                time.sleep(0.15)
            if saved >= config.REFERENCE_SAMPLES_PER_PERSON:
                capturing = False
        cv2.putText(frame, f"target: {name}  saved: {saved}",
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        cv2.putText(frame, "press S to capture, Q to quit",
                    (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 1)
        cv2.imshow(window, frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        if key == ord("s"):
            capturing = True

    cap.release()
    cv2.destroyAllWindows()
    print(f"Done. {saved} samples for '{name}' in {config.FACES_DIR}")


if __name__ == "__main__":
    person = sys.argv[1] if len(sys.argv) > 1 else "person1"
    main(person)
