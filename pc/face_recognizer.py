"""Lightweight face recogniser that needs only numpy + opencv.

Each reference face is normalised to a small grayscale image, flattened and
L2-normalised into an "embedding". Recognition is cosine similarity against
the stored embeddings. This is intentionally simple and robust enough for a
3-person class demo, and it runs instantly on any laptop.

If opencv-contrib-python is installed, cv2.face.LBPHFaceRecognizer is used
automatically; otherwise the numpy cosine-similarity fallback is used.
"""
import os
import glob
import numpy as np
import cv2

import config

try:
    from cv2 import face as _cv2_face  # optional, only present in contrib
    _HAS_CONTRIB = True
except Exception:
    _cv2_face = None
    _HAS_CONTRIB = False


def _embedding(face_bgr):
    gray = cv2.cvtColor(face_bgr, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(gray, config.FACE_SIZE)
    vec = resized.astype(np.float32).flatten()
    norm = np.linalg.norm(vec)
    return vec / (norm + 1e-8)


def _person_from_filename(path):
    base = os.path.basename(path)            # e.g. person1_03.png
    return base.split("_")[0].split(".")[0]  # -> person1


class FaceRecogniser:
    def __init__(self):
        self._labels = []
        self._embeddings = []
        self._lbph = None
        self._lbph_label_map = []

        if _HAS_CONTRIB:
            self._build_lbph()
        else:
            self._build_numpy()

    # ---- numpy fallback ---------------------------------------------------
    def _build_numpy(self):
        self._embeddings = []
        self._labels = []
        files = sorted(glob.glob(os.path.join(config.FACES_DIR, "*.png"))
                       + glob.glob(os.path.join(config.FACES_DIR, "*.jpg")))
        for path in files:
            img = cv2.imread(path)
            if img is None:
                continue
            self._embeddings.append(_embedding(img))
            self._labels.append(_person_from_filename(path))
        self._embeddings = (np.stack(self._embeddings)
                            if self._embeddings else np.zeros((0, 1)))

    # ---- optional LBPH (contrib) ------------------------------------------
    def _build_lbph(self):
        files = sorted(glob.glob(os.path.join(config.FACES_DIR, "*.png"))
                       + glob.glob(os.path.join(config.FACES_DIR, "*.jpg")))
        if not files:
            return
        images, labels, seen = [], [], {}
        for path in files:
            img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
            if img is None:
                continue
            name = _person_from_filename(path)
            if name not in seen:
                seen[name] = len(seen)
                self._lbph_label_map.append(name)
            images.append(cv2.resize(img, config.FACE_SIZE))
            labels.append(seen[name])
        self._lbph = _cv2_face.LBPHFaceRecognizer_create()
        self._lbph.train(images, np.array(labels))

    # ---- public API -------------------------------------------------------
    def recognize(self, face_bgr):
        if not self.is_trained():
            return None, 0.0

        if self._lbph is not None:
            gray = cv2.cvtColor(face_bgr, cv2.COLOR_BGR2GRAY)
            label, conf = self._lbph.predict(cv2.resize(gray, config.FACE_SIZE))
            # LBPH confidence: lower is better; convert to a 0..1 score
            score = float(max(0.0, 1.0 - conf / 100.0))
            name = self._lbph_label_map[label]
            return (name if score >= config.RECOGNITION_THRESHOLD else None), score

        emb = _embedding(face_bgr)
        sims = self._embeddings @ emb
        best = int(np.argmax(sims))
        score = float(sims[best])
        if score >= config.RECOGNITION_THRESHOLD:
            return self._labels[best], score
        return None, score

    def is_trained(self):
        return self._lbph is not None or len(self._labels) > 0
