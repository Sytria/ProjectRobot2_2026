# PC-side application

Python application that captures the camera feed, detects and recognises a
face, protects the biometric data by hashing it, and sends the matching
number to the micro:bit over USB serial.

## Module map

| File | Responsibility |
|---|---|
| `main.py` | main loop: capture -> detect -> recognise -> hash -> send -> draw HUD |
| `train.py` | capture reference face images for one person |
| `face_detector.py` | Haar cascade detection, returns the largest face box |
| `face_recognizer.py` | LBPH recogniser if opencv-contrib is present, otherwise a numpy cosine-similarity fallback |
| `face_hasher.py` | SHA-256 digest of the face embedding, plus hash record persistence |
| `serial_sender.py` | USB serial link to the micro:bit, with automatic mock fallback |
| `config.py` | every tunable parameter (camera, thresholds, serial, person-to-number map) |

## Data flow

```
camera frame
   -> FaceDetector.detect()          largest face box
   -> FaceRecogniser.recognize()     (name, score) or (None, score)
   -> number_for(name)               config.PERSON_TO_NUMBER lookup
   -> SerialSender.send_number()     "1\n" over UART at 115200
   -> FaceHasher.hash_embedding()    SHA-256 written to data/hashes/
```

## Run

```powershell
pip install -r ../requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 1. register each person once
python train.py person1
python train.py person2
python train.py person3

# 2. run the demo
python main.py
```

Keys: `S` starts capturing in `train.py`, `Q` quits either program.

## Design notes

**No mandatory machine-learning dependency.** The project runs on a stock
`opencv-python` install. If `opencv-contrib-python` happens to be installed,
`face_recognizer.py` switches to LBPH automatically; otherwise it uses an
L2-normalised grayscale embedding with cosine similarity. This keeps the
submission reproducible on any lab machine.

**The demo never blocks on hardware.** `serial_sender.py` probes for a
micro:bit by USB description (`micro`, `daplink`, `mbed`). If nothing is
found it enters mock mode and prints the number to the console instead, so the
full pipeline can be demonstrated and screenshotted before the board is
connected. The HUD shows `serial: LIVE` or `serial: MOCK`.

**Detection picks only the largest face.** Multiple faces in frame would make
the serial output flicker between numbers. Taking the largest box means the
person closest to the camera wins, which is predictable during a demo.

**Tuning lives in `config.py`.** Nothing is hard-coded in the algorithm files.
The two values that matter most:

- `RECOGNITION_THRESHOLD` (default 0.72) — lower it if a registered person is
  reported as unknown, raise it if two people are confused for each other.
- `REFERENCE_SAMPLES_PER_PERSON` (default 15) — more samples tolerate more
  variation in pose, at the cost of a slower `train.py` run.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `could not open camera` | camera index wrong or in use | change `CAMERA_INDEX`, close other apps using the webcam |
| every face reports `unknown` | no reference faces, or threshold too high | run `train.py` first, then lower `RECOGNITION_THRESHOLD` |
| two people always confused | threshold too low, or samples too similar | raise the threshold, re-capture under even lighting |
| `[serial] no micro:bit found` | board not connected or wrong driver | connect the board; mock mode still lets the demo run |
| recognition collapses when light changes | intensity-based embedding is not illumination invariant | keep demo lighting constant, or install `opencv-contrib-python` for LBPH |
