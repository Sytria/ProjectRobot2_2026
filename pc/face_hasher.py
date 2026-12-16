"""Protect face data by hashing it (requirement #4 of the project).

Every recognised face embedding is turned into a SHA-256 digest. Only the
hash is persisted to disk / sent over the wire in a real product, so the
raw biometric image never leaves the recogniser module in recoverable form.
"""
import os
import time
import hashlib

import config


def hash_embedding(embedding_bytes):
    return hashlib.sha256(embedding_bytes).hexdigest()


def save_hash(person_name, hex_digest):
    os.makedirs(config.HASHES_DIR, exist_ok=True)
    stamp = time.strftime("%Y%m%d_%H%M%S")
    path = os.path.join(config.HASHES_DIR, f"{person_name}_{stamp}.sha256")
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"name={person_name}\nsha256={hex_digest}\n")
    return path
