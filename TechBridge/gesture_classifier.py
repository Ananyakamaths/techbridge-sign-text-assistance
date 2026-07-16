"""
Gesture Classifier
==================
Hybrid classifier:
  1. Rule-based for foundational gestures (fast, no model needed)
  2. ML RandomForest for full ISL alphabet + words (requires trained model)
"""

import numpy as np
import pickle
import os
from config import MODEL_PATH, LABEL_PATH


# ─── Landmark indices (MediaPipe Hand) ────────────────────────────────────────
WRIST        = 0
THUMB_CMC, THUMB_MCP, THUMB_IP, THUMB_TIP              = 1, 2, 3, 4
INDEX_MCP, INDEX_PIP, INDEX_DIP, INDEX_TIP              = 5, 6, 7, 8
MIDDLE_MCP, MIDDLE_PIP, MIDDLE_DIP, MIDDLE_TIP          = 9, 10, 11, 12
RING_MCP, RING_PIP, RING_DIP, RING_TIP                  = 13, 14, 15, 16
PINKY_MCP, PINKY_PIP, PINKY_DIP, PINKY_TIP              = 17, 18, 19, 20


def _lm(landmarks, idx):
    """Return (x, y, z) for a landmark index."""
    lm = landmarks[idx]
    return np.array([lm.x, lm.y, lm.z])


def get_finger_states(landmarks):
    """
    Returns dict of {finger: True/False} where True = extended/open.
    Uses y-coordinate comparison (lower y = higher on screen = extended).
    """
    lm = landmarks

    # Thumb: compare x-axis (horizontal) — left hand vs right hand
    thumb_open = lm[THUMB_TIP].x < lm[THUMB_IP].x  # right hand heuristic

    # Curl test: tip.y < pip.y → finger is extended
    index_open  = lm[INDEX_TIP].y  < lm[INDEX_PIP].y
    middle_open = lm[MIDDLE_TIP].y < lm[MIDDLE_PIP].y
    ring_open   = lm[RING_TIP].y   < lm[RING_PIP].y
    pinky_open  = lm[PINKY_TIP].y  < lm[PINKY_PIP].y

    return {
        "thumb":  thumb_open,
        "index":  index_open,
        "middle": middle_open,
        "ring":   ring_open,
        "pinky":  pinky_open,
    }


def rule_based_classify(landmarks):
    """
    Fast rule-based classification for the 10 most common foundational gestures.
    Returns (label, confidence) or (None, 0) if no match.
    """
    fs = get_finger_states(landmarks)
    t, i, m, r, p = fs["thumb"], fs["index"], fs["middle"], fs["ring"], fs["pinky"]

    # Fist — all closed
    if not i and not m and not r and not p:
        if not t:
            return ("Fist", 0.95)
        # Thumbs Up — only thumb open (check thumb points up)
        lm = landmarks
        if lm[THUMB_TIP].y < lm[THUMB_MCP].y:
            return ("Thumbs Up", 0.95)
        if lm[THUMB_TIP].y > lm[THUMB_MCP].y:
            return ("Thumbs Down", 0.93)

    # Open hand / Five — all open
    if t and i and m and r and p:
        return ("Open Hand", 0.95)

    # Peace / V-sign — index + middle open, others closed
    if not t and i and m and not r and not p:
        return ("Peace", 0.92)

    # Pointing — only index
    if not t and i and not m and not r and not p:
        return ("Pointing", 0.93)

    # Rock — index + pinky
    if not t and i and not m and not r and p:
        return ("Rock", 0.93)

    # OK — thumb + index close, others open
    lm = landmarks
    dist_thumb_index = np.linalg.norm(
        np.array([lm[THUMB_TIP].x, lm[THUMB_TIP].y]) -
        np.array([lm[INDEX_TIP].x, lm[INDEX_TIP].y])
    )
    if dist_thumb_index < 0.06 and m and r and p:
        return ("OK", 0.91)

    # ILY (I Love You) — thumb + index + pinky
    if t and i and not m and not r and p:
        return ("ILY Sign", 0.92)

    # Shaka — thumb + pinky
    if t and not i and not m and not r and p:
        return ("Shaka", 0.90)

    # Number 1 — only index
    if not t and i and not m and not r and not p:
        return ("1", 0.88)

    # Number 2 — index + middle only (similar to peace — context dependent)
    # Already handled as Peace above

    # Number 4 — four fingers, no thumb
    if not t and i and m and r and p:
        return ("4", 0.88)

    # Thumbs Down — special check
    if not i and not m and not r and not p and t:
        if lm[THUMB_TIP].y > lm[THUMB_MCP].y + 0.05:
            return ("Thumbs Down", 0.91)

    return (None, 0.0)


def normalize_landmarks(landmarks):
    """
    Normalize 21 landmarks to be relative to wrist and scale-invariant.
    Returns a flat array of 63 values (21 * 3).
    """
    pts = np.array([[lm.x, lm.y, lm.z] for lm in landmarks])
    # Translate so wrist is origin
    pts = pts - pts[0]
    # Scale by max distance from wrist
    scale = np.max(np.linalg.norm(pts, axis=1)) + 1e-8
    pts = pts / scale
    return pts.flatten()


class GestureClassifier:
    def __init__(self):
        self.model = None
        self.labels = []
        self._load_model()

    def _load_model(self):
        """Load pre-trained ML model if available."""
        try:
            if os.path.exists(MODEL_PATH) and os.path.exists(LABEL_PATH):
                with open(MODEL_PATH, "rb") as f:
                    self.model = pickle.load(f)
                with open(LABEL_PATH, "rb") as f:
                    self.labels = pickle.load(f)
                print(f"[Classifier] ML model loaded — {len(self.labels)} classes")
            else:
                print("[Classifier] No ML model found — using rule-based only")
        except Exception as e:
            print(f"[Classifier] Model load error: {e}")
            self.model = None

    def reload_model(self):
        """Reload after re-training."""
        self._load_model()

    def predict(self, landmarks, use_ml=True):
        """
        Main prediction method.
        Returns: (label, confidence, source)
        source = 'rule' | 'ml' | 'unknown'
        """
        if landmarks is None:
            return ("No Hand", 0.0, "unknown")

        # 1. Try rule-based first (fast + reliable for basic gestures)
        label, conf = rule_based_classify(landmarks)
        if label and conf >= 0.90:
            return (label, conf, "rule")

        # 2. Fall back to ML model
        if use_ml and self.model is not None:
            try:
                features = normalize_landmarks(landmarks).reshape(1, -1)
                proba = self.model.predict_proba(features)[0]
                best_idx = np.argmax(proba)
                best_conf = proba[best_idx]
                if best_conf >= 0.45:
                    return (self.labels[best_idx], float(best_conf), "ml")
            except Exception as e:
                print(f"[Classifier] ML predict error: {e}")

        # 3. If rule matched but lower conf
        if label:
            return (label, conf, "rule")

        return ("Unknown", 0.0, "unknown")

    def has_model(self):
        return self.model is not None

    def model_classes(self):
        return self.labels
