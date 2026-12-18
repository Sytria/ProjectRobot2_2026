# Project-wide configuration. All tunable parameters live here so the
# detection / recognition modules stay free of hard-coded magic numbers.
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
HASHES_DIR = os.path.join(DATA_DIR, "hashes")        # hashed reference digests
EMBEDDINGS_FILE = os.path.join(DATA_DIR, "face_embeddings.npz")

# Camera
CAMERA_INDEX = 0
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# Face detection (OpenCV Haar cascade)
DETECT_SCALE_FACTOR = 1.1
DETECT_MIN_NEIGHBORS = 5
DETECT_MIN_SIZE = (80, 80)

# Face recognition (lightweight embedding, no extra ML deps required)
# Reference samples are stored as numeric vectors only - no face image is
# ever written to disk, so the store cannot be turned back into a photo.
FACE_SIZE = (64, 64)                 # normalised size used for embedding
RECOGNITION_THRESHOLD = 0.66         # cosine similarity threshold (0..1)
                                     # calibrated with evaluate.py: inter-person
                                     # max 0.540, intra-person min 0.780
REFERENCE_SAMPLES_PER_PERSON = 15    # how many frames train.py captures

# Serial link to the micro:bit
SERIAL_PORT = "auto"      # "auto" tries to detect the micro:bit, else mock
SERIAL_BAUDRATE = 115200
SERIAL_TIMEOUT = 1

# person name  ->  number shown on the micro:bit LED matrix
PERSON_TO_NUMBER = {
    "person1": 1,
    "person2": 2,
    "person3": 3,
}
DEFAULT_NUMBER = 0  # shown when the face is unknown
