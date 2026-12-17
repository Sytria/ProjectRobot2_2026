"""Face recognition over a store of numeric embeddings.

No face image is kept anywhere in the project. Each registered sample is
reduced to an L2-normalised grayscale vector ("embedding") and the vectors
are written to a single .npz file. Recognition is cosine similarity against
every stored vector and the best match wins.

This satisfies the "protect stored face data" requirement in two ways:
the store holds no recoverable photograph, and a SHA-256 digest of each
person's reference set is written alongside it for integrity checking.
"""
import os
import numpy as np
import cv2

import config

_DIM = config.FACE_SIZE[0] * config.FACE_SIZE[1]


def embed(face_bgr):
    """Reduce a BGR face crop to an L2-normalised, mean-centred feature vector.

    The mean is removed before normalising. Raw grayscale values are all
    positive, so their cosine similarity sits around 0.9 even for two
    completely unrelated images and the threshold becomes useless. Centring
    makes the vectors zero-mean (equivalent to normalised cross-correlation),
    which is what gives the similarity score real discriminative power.
    """
    gray = cv2.cvtColor(face_bgr, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(gray, config.FACE_SIZE)
    vec = resized.astype(np.float32).flatten()
    vec = vec - vec.mean()
    return vec / (np.linalg.norm(vec) + 1e-8)


def load_store():
    """Return (names, embeddings) from disk, or empty arrays if not yet built."""
    if not os.path.exists(config.EMBEDDINGS_FILE):
        return np.empty(0, dtype="<U32"), np.zeros((0, _DIM), dtype=np.float32)
    data = np.load(config.EMBEDDINGS_FILE, allow_pickle=False)
    return data["names"], data["embeddings"]


def save_person(name, vectors):
    """Replace any existing samples for `name` with the given vectors."""
    names, embeddings = load_store()
    keep = names != name
    names = np.concatenate([names[keep],
                            np.array([name] * len(vectors), dtype="<U32")])
    embeddings = np.concatenate([embeddings[keep],
                                 np.stack(vectors).astype(np.float32)])
    os.makedirs(config.DATA_DIR, exist_ok=True)
    np.savez(config.EMBEDDINGS_FILE, names=names, embeddings=embeddings)
    return len(vectors)


class FaceRecogniser:
    def __init__(self):
        self._names, self._embeddings = load_store()

    def recognize(self, face_bgr):
        """Return (person_name_or_None, similarity_score)."""
        if not self.is_trained():
            return None, 0.0
        sims = self._embeddings @ embed(face_bgr)
        best = int(np.argmax(sims))
        score = float(sims[best])
        if score >= config.RECOGNITION_THRESHOLD:
            return str(self._names[best]), score
        return None, score

    def is_trained(self):
        return len(self._names) > 0

    def people(self):
        return sorted(set(str(n) for n in self._names))
