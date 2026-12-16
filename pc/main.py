"""Main demo loop for ProjectRobot2 (Part 2).

Pipeline per frame:
    camera frame -> detect face -> recognise person -> map to number
                 -> hash the face embedding -> send number to micro:bit
                 -> draw debug overlay on screen

Press 'q' to quit. Works without a micro:bit (serial falls back to mock).
"""
import cv2
import numpy as np

import config
from face_detector import FaceDetector
from face_recognizer import FaceRecogniser
from face_hasher import hash_embedding, save_hash
from serial_sender import SerialSender


def number_for(person):
    if person is None:
        return config.DEFAULT_NUMBER
    return config.PERSON_TO_NUMBER.get(person, config.DEFAULT_NUMBER)


def main():
    detector = FaceDetector()
    recogniser = FaceRecogniser()
    sender = SerialSender()

    cap = cv2.VideoCapture(config.CAMERA_INDEX)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.FRAME_HEIGHT)

    last_person = None
    status = "no reference faces yet - run train.py first" if not recogniser.is_trained() else "ready"

    while True:
        ok, frame = cap.read()
        if not ok:
            break

        box = detector.detect(frame)
        person, score = None, 0.0
        if box is not None:
            x, y, w, h = box
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            face = detector.crop(frame, box)
            person, score = recogniser.recognize(face)
            number = number_for(person)
            sender.send_number(number)

            # protect the face data: hash the embedding, persist once per person
            emb = (cv2.resize(cv2.cvtColor(face, cv2.COLOR_BGR2GRAY),
                              config.FACE_SIZE).astype(np.float32).tobytes())
            hex_digest = hash_embedding(emb)
            if person != last_person:
                save_hash(person or "unknown", hex_digest)
                last_person = person

            label = f"{person or 'unknown'} ({score:.2f}) -> {number}"
            cv2.putText(frame, label, (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(frame, "sha256: " + hex_digest[:16] + "...",
                        (10, frame.shape[0] - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 200, 255), 1)

        hud = "serial: " + ("MOCK" if sender.is_mock else "LIVE")
        cv2.putText(frame, hud, (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        cv2.putText(frame, status, (10, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
        cv2.putText(frame, "press Q to quit", (10, 90),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)

        cv2.imshow("ProjectRobot2 - Face Recognition", frame)
        if (cv2.waitKey(1) & 0xFF) == ord("q"):
            break

    cap.release()
    sender.close()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
