# PC-side application

Python application that captures the camera feed, detects and recognises a
face, protects the biometric data by hashing it, and sends the matching
number to the micro:bit over USB serial.

## Module map

| File | Responsibility |
|---|---|
| `main.py` | main loop: capture -> detect -> recognise -> hash -> send -> draw HUD |
| `train.py` | register one person: capture embeddings in memory, save vectors only |
| `evaluate.py` | intra/inter-person similarity statistics and threshold calibration |
| `face_detector.py` | Haar cascade detection, returns the largest face box |
| `face_recognizer.py` | embedding store (load/save) plus cosine-similarity recognition |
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

# 2. calibrate the threshold once at least two people are registered
python evaluate.py

# 3. run the demo
python main.py
```

Keys: `S` starts capturing in `train.py`, `Q` quits either program.

`evaluate.py` prints the intra-person and inter-person similarity
distributions, checks whether they are separable, and sweeps the threshold with
leave-one-out validation. Put the suggested value into
`RECOGNITION_THRESHOLD` in `config.py`.

## Design notes

**No face image is ever written to disk.** `train.py` converts each captured
crop to a feature vector in memory and saves only the vectors to
`data/face_embeddings.npz`. The store cannot be turned back into a usable
photograph, which is what the "protect stored face data" requirement asks for.
A SHA-256 digest of each person's reference set is written to `data/hashes/`
for integrity checking.

**Vectors are mean-centred before normalising.** Raw grayscale values are all
positive, so their cosine similarity is around 0.9 even for two unrelated
images and any threshold becomes meaningless. Removing the mean first
(equivalent to normalised cross-correlation) is what makes the score
discriminative: a registered person scores near 1.0, an unknown face scores
near 0.

**No mandatory machine-learning dependency.** The project runs on a stock
`opencv-python` install - no `opencv-contrib`, no `dlib`, no model downloads.
This keeps the submission reproducible on any lab machine.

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

- `RECOGNITION_THRESHOLD` (default 0.72) — calibrate this on real faces before
  the demo. Register two people, print the score for each, and pick a value
  roughly halfway between the genuine score and the impostor score. Lower it
  if a registered person is reported as unknown, raise it if two people are
  confused for each other.
- `REFERENCE_SAMPLES_PER_PERSON` (default 15) — more samples tolerate more
  variation in pose, at the cost of a slower `train.py` run.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `could not open camera` | camera index wrong or in use | change `CAMERA_INDEX`, close other apps using the webcam |
| every face reports `unknown` | no reference faces, or threshold too high | run `train.py` first, then lower `RECOGNITION_THRESHOLD` |
| two people always confused | threshold too low, or samples too similar | raise the threshold, re-capture under even lighting |
| `[serial] no micro:bit found` | board not connected or wrong driver | connect the board; mock mode still lets the demo run |
| recognition collapses when light changes | the embedding is intensity based and not illumination invariant | keep demo lighting constant, or apply histogram equalisation in `embed()` |
