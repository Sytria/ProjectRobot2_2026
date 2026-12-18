"""Evaluate the reference store and suggest a similarity threshold.

Run this after registering at least two people:

    python evaluate.py

It reports two distributions:

  intra-person  similarity between different samples of the SAME person
  inter-person  similarity between samples of DIFFERENT people

A usable threshold sits between the highest inter-person score and the lowest
intra-person score. The script sweeps the threshold with leave-one-out
validation and prints the value that classifies every stored sample correctly,
so `RECOGNITION_THRESHOLD` is calibrated from measurements rather than guessed.
"""
import itertools

import numpy as np

import config
from face_recognizer import load_store


def _pairwise(a, b):
    """Cosine similarity between two normalised vectors."""
    return float(a @ b)


def _fmt(vals):
    if not vals:
        return "n=0"
    v = np.asarray(vals)
    return (f"n={len(v):<4d} min={v.min():.3f}   mean={v.mean():.3f}   "
            f"max={v.max():.3f}")


def _loo_accuracy(names, embs, threshold):
    """Leave-one-out accuracy: hold each sample out, classify it from the rest."""
    labels = [str(n) for n in names]
    correct = 0
    for i in range(len(labels)):
        mask = np.ones(len(labels), dtype=bool)
        mask[i] = False
        sims = embs[mask] @ embs[i]
        best = int(np.argmax(sims))
        best_score = float(sims[best])
        pred = labels[int(np.nonzero(mask)[0][best])] if best_score >= threshold else None
        if pred == labels[i]:
            correct += 1
    return correct / len(labels)


def main():
    names, embs = load_store()
    if len(names) == 0:
        print("Reference store is empty - run train.py first.")
        return

    labels = [str(n) for n in names]
    groups = {}
    for i, name in enumerate(labels):
        groups.setdefault(name, []).append(i)

    print(f"Loaded {len(labels)} vectors for {len(groups)} people")
    for name in sorted(groups):
        print(f"  {name:<12} {len(groups[name])} samples")
    print()

    intra, inter = [], []
    for idx in groups.values():
        for a, b in itertools.combinations(idx, 2):
            intra.append(_pairwise(embs[a], embs[b]))
    for p, q in itertools.combinations(sorted(groups), 2):
        for a in groups[p]:
            for b in groups[q]:
                inter.append(_pairwise(embs[a], embs[b]))

    print("Intra-person similarity (same person, different samples)")
    print("  " + _fmt(intra))
    print("Inter-person similarity (different people)")
    print("  " + _fmt(inter))
    print()

    if intra and inter:
        gap_low, gap_high = max(inter), min(intra)
        if gap_low < gap_high:
            print(f"Separable: YES  (inter max {gap_low:.3f} < intra min {gap_high:.3f}, "
                  f"gap {gap_high - gap_low:.3f})")
        else:
            print(f"Separable: NO   (inter max {gap_low:.3f} >= intra min {gap_high:.3f}) "
                  "- re-capture under more consistent lighting and pose")

    # sweep the threshold and keep the value with the best leave-one-out accuracy
    best_t, best_acc = config.RECOGNITION_THRESHOLD, -1.0
    grid = np.round(np.arange(0.30, 0.991, 0.01), 2)
    sweep = []
    for t in grid:
        acc = _loo_accuracy(names, embs, float(t))
        sweep.append((float(t), acc))
        if acc > best_acc:
            best_acc, best_t = acc, float(t)

    # among all thresholds with the best accuracy, prefer the most central one
    tied = [t for t, acc in sweep if acc == best_acc]
    if tied:
        best_t = tied[len(tied) // 2]

    print()
    print(f"Leave-one-out accuracy at best threshold {best_t:.2f}: "
          f"{best_acc * 100:.1f}% ({int(round(best_acc * len(labels)))}/{len(labels)})")
    current_acc = _loo_accuracy(names, embs, config.RECOGNITION_THRESHOLD)
    print(f"Leave-one-out accuracy at current config ({config.RECOGNITION_THRESHOLD:.2f}): "
          f"{current_acc * 100:.1f}%")
    print()
    print(f"Suggested: RECOGNITION_THRESHOLD = {best_t:.2f}   "
          f"(currently {config.RECOGNITION_THRESHOLD:.2f} in config.py)")


if __name__ == "__main__":
    main()
