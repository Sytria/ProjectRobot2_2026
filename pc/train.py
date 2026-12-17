"""Register one person without ever writing a face image to disk.

Usage:
    python train.py person1
    python train.py person2
    python train.py person3

Press S to start capturing, Q to quit. Frames are converted to embeddings in
memory; only the vectors are saved (data/face_embeddings.npz). Re-running for
an existing name replaces that person's samples.
"""
import sys
import hashlib
import time

import cv2
import numpy as np

import config
from face_detector import FaceDetector
from face_recognizer import embed, save_person
from face_hasher import save_hash


def main(name):
    detector = FaceDetector()
    cap = cv2.VideoCapture(config.CAMERA_INDEX)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.FRAME_HEIGHT)
    if not cap.isOpened():
        raise RuntimeError(f"Could not open camera index {config.CAMERA_INDEX}")

    vectors = []
    capturing = False
    window = "Register " + name
    target = config.REFERENCE_SAMPLES_PER_PERSON

    while True:
        ok, frame = cap.read()
        if not ok:
            break
        box = detector.detect(frame)
        if box is not None:
            x, y, w, h = box
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            if capturing and len(vectors) < target:
                vectors.append(embed(detector.crop(frame, box)))
                time.sleep(0.12)   # small gap so samples are not identical
        if len(vectors) >= target:
            capturing = False

        cv2.putText(frame, f"target: {name}   samples: {len(vectors)}/{target}",
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        hint = "press S to capture, Q to quit" if not capturing else "capturing..."
        cv2.putText(frame, hint, (10, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 1)
        cv2.imshow(window, frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        if key == ord("s") and len(vectors) < target:
            capturing = True

    cap.release()
    cv2.destroyAllWindows()

    if not vectors:
        print("No samples captured - nothing saved.")
        return

    save_person(name, vectors)
    digest = hashlib.sha256(np.stack(vectors).tobytes()).hexdigest()
    path = save_hash(name, digest)

    print(f"Registered '{name}' with {len(vectors)} samples.")
    print(f"Vectors  : {config.EMBEDDINGS_FILE}")
    print(f"Digest   : {path}")
    print("No face image was written to disk.")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "person1")
