"""
Model Trainer
=============
Collects landmark samples from webcam and trains a RandomForest classifier.
Supports incremental training — adds new classes without losing existing ones.
"""

import os
import pickle
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
from config import MODEL_PATH, LABEL_PATH, TRAIN_DATA_PATH, TRAINING_SAMPLES


def normalize_landmarks_from_list(raw_list):
    """Normalize a flat list of 63 landmark values."""
    pts = np.array(raw_list).reshape(21, 3)
    pts = pts - pts[0]
    scale = np.max(np.linalg.norm(pts, axis=1)) + 1e-8
    return (pts / scale).flatten().tolist()


def load_training_data():
    """Load existing training CSV."""
    if os.path.exists(TRAIN_DATA_PATH):
        df = pd.read_csv(TRAIN_DATA_PATH)
        return df
    return pd.DataFrame()


def save_sample(label: str, landmark_features: list):
    """Append a single training sample to the CSV."""
    row = {"label": label}
    for i, v in enumerate(landmark_features):
        row[f"f{i}"] = v
    df_new = pd.DataFrame([row])
    if os.path.exists(TRAIN_DATA_PATH):
        df_new.to_csv(TRAIN_DATA_PATH, mode="a", header=False, index=False)
    else:
        df_new.to_csv(TRAIN_DATA_PATH, index=False)


def train_model():
    """
    Train RandomForest on collected landmark data.
    Returns (accuracy, n_classes, class_list) or raises on failure.
    """
    df = load_training_data()
    if df.empty or len(df) < 10:
        raise ValueError("Not enough training data. Collect more samples first.")

    labels = df["label"].values
    features = df.drop(columns=["label"]).values

    unique_classes = sorted(set(labels))
    if len(unique_classes) < 2:
        raise ValueError("Need at least 2 gesture classes to train.")

    le = LabelEncoder()
    y = le.fit_transform(labels)

    X_train, X_test, y_train, y_test = train_test_split(
        features, y, test_size=0.2, random_state=42, stratify=y
        if len(unique_classes) > 1 else None
    )

    clf = RandomForestClassifier(
        n_estimators=150,
        max_depth=20,
        min_samples_split=2,
        random_state=42,
        n_jobs=-1
    )
    clf.fit(X_train, y_train)
    acc = accuracy_score(y_test, clf.predict(X_test))

    # Save model
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(clf, f)
    with open(LABEL_PATH, "wb") as f:
        pickle.dump(le.classes_.tolist(), f)

    return acc, len(unique_classes), le.classes_.tolist()


def get_class_counts():
    """Return dict of {label: sample_count}."""
    df = load_training_data()
    if df.empty:
        return {}
    return df["label"].value_counts().to_dict()


def delete_class(label: str):
    """Remove all samples for a given label."""
    df = load_training_data()
    if df.empty:
        return
    df = df[df["label"] != label]
    df.to_csv(TRAIN_DATA_PATH, index=False)
