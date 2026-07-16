"""
Generate Test Sample Images
===========================
Creates labeled placeholder images for the test_samples/ folder.
These serve as demo slides showing each ISL gesture label.
Run this once to populate test_samples/.
"""

import cv2
import numpy as np
import os

BASE_DIR     = os.path.dirname(os.path.abspath(__file__))
SAMPLES_DIR  = os.path.join(BASE_DIR, "test_samples")
os.makedirs(SAMPLES_DIR, exist_ok=True)

# ISL gesture samples with emoji description
SAMPLES = [
    # (filename,       label,          emoji,  description,                       bg_color)
    ("01_thumbs_up",   "Thumbs Up",    "👍",   "Thumb extended upward\nAll fingers closed\nMeans: Yes / Good",   (20, 80, 40)),
    ("02_thumbs_down", "Thumbs Down",  "👎",   "Thumb extended downward\nAll fingers closed\nMeans: No / Bad",   (60, 20, 80)),
    ("03_open_hand",   "Open Hand",    "🖐️",  "All 5 fingers extended\nPalm facing forward\nMeans: Hello / Five", (20, 60, 100)),
    ("04_fist",        "Fist",         "✊",   "All fingers curled in\nThumb beside index\nMeans: Stop / No",    (80, 30, 30)),
    ("05_peace",       "Peace",        "✌️",   "Index+Middle extended\nOthers folded\nMeans: Peace / Two",       (30, 80, 70)),
    ("06_ok",          "OK",           "👌",   "Thumb+Index tip touch\nOthers extended\nMeans: OK / Perfect",    (80, 70, 10)),
    ("07_rock",        "Rock",         "🤘",   "Index+Pinky extended\nOthers folded\nMeans: Rock On",            (80, 20, 60)),
    ("08_pointing",    "Pointing",     "☝️",   "Only index extended\nPointing upward\nMeans: Look / One",        (10, 70, 80)),
    ("09_ily",         "ILY Sign",     "🤟",   "Thumb+Index+Pinky up\nI Love You sign\nISL greeting",            (60, 10, 80)),
    ("10_shaka",       "Shaka",        "🤙",   "Thumb+Pinky extended\nCall Me / Hang Loose\nISL casual sign",    (80, 50, 10)),
    ("11_hello",       "Hello",        "👋",   "Open palm wave\nMoves side to side\nMeans: Hello / Hi",          (20, 50, 80)),
    ("12_thank_you",   "Thank You",    "🙏",   "Flat hand from chin\nMoves forward\nMeans: Thank You",           (10, 60, 50)),
    ("13_yes",         "Yes",          "✅",   "Fist nods up/down\nLike a head nod\nMeans: Yes / Agree",         (20, 70, 30)),
    ("14_no",          "No",           "❌",   "Index+Middle close\nAgainst thumb quickly\nMeans: No / Disagree", (80, 10, 20)),
    ("15_help",        "Help",         "🆘",   "Fist on open palm\nBoth lift together\nMeans: Help / Assist",    (80, 40, 0)),
    ("16_water",       "Water",        "💧",   "W-hand taps chin\nTaps twice\nMeans: Water",                     (10, 40, 80)),
    ("17_food",        "Food",         "🍲",   "Fingertips to mouth\nTaps twice\nMeans: Food / Eat",             (60, 60, 10)),
    ("18_home",        "Home",         "🏠",   "Fingertips tap cheek\nThen flat hand taps\nMeans: Home / House", (50, 30, 70)),
    ("19_i_love_you",  "I Love You",   "❤️",  "Arms cross over chest\nSelf-hug gesture\nMeans: I Love You",     (10, 10, 80)),
    ("20_emergency",   "Emergency",    "🚨",   "E-hand shakes rapidly\nAlerted expression\nMeans: Emergency",    (0, 0, 100)),
]


def make_sample_image(filename, label, emoji, description, bg_color):
    W, H = 640, 480
    img  = np.zeros((H, W, 3), dtype=np.uint8)

    # Background gradient
    for row in range(H):
        t   = row / H
        r   = int(bg_color[0] * (1 - t) + 10 * t)
        g   = int(bg_color[1] * (1 - t) + 10 * t)
        b   = int(bg_color[2] * (1 - t) + 10 * t)
        img[row, :] = (b, g, r)

    # Accent border
    cv2.rectangle(img, (3, 3), (W-3, H-3), (0, 200, 160), 3)
    cv2.rectangle(img, (8, 8), (W-8, H-8), (120, 60, 220), 1)

    # Header bar
    cv2.rectangle(img, (0, 0), (W, 70), (18, 18, 30), -1)
    cv2.putText(img, "TechBridge ISL Sample", (16, 28),
                cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 200, 160), 1, cv2.LINE_AA)
    cv2.putText(img, "Indian Sign Language", (16, 52),
                cv2.FONT_HERSHEY_SIMPLEX, 0.42, (120, 120, 120), 1, cv2.LINE_AA)

    # Large emoji representation (ASCII substitute)
    emoji_text = emoji.encode('ascii', 'ignore').decode('ascii') or label[0]

    # Gesture icon circle
    cv2.circle(img, (W//2, 200), 100, (30, 30, 50), -1)
    cv2.circle(img, (W//2, 200), 100, (0, 200, 160), 3)

    # Gesture label (large)
    font = cv2.FONT_HERSHEY_DUPLEX
    (lw, lh), _ = cv2.getTextSize(label, font, 1.4, 2)
    cv2.putText(img, label, (W//2 - lw//2, 215), font, 1.4,
                (240, 240, 240), 2, cv2.LINE_AA)

    # Description lines
    for li, line in enumerate(description.split("\n")):
        (dw, _), _ = cv2.getTextSize(line, cv2.FONT_HERSHEY_SIMPLEX, 0.55, 1)
        cv2.putText(img, line, (W//2 - dw//2, 330 + li * 32),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, (200, 200, 200), 1, cv2.LINE_AA)

    # Footer
    cv2.rectangle(img, (0, H-45), (W, H), (18, 18, 30), -1)
    cv2.putText(img, "Place your hand in front of camera to test this gesture",
                (10, H-15), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (120, 120, 120), 1, cv2.LINE_AA)

    # Hand silhouette (simple polygon art)
    draw_hand_art(img, W//2, 200)

    path = os.path.join(SAMPLES_DIR, f"{filename}.jpg")
    cv2.imwrite(path, img)
    print(f"  Created: {filename}.jpg")
    return path


def draw_hand_art(img, cx, cy):
    """Draw a simple stylized hand icon."""
    # Palm
    pts_palm = np.array([
        [cx-35, cy+40], [cx+35, cy+40],
        [cx+45, cy-20], [cx-45, cy-20]
    ], dtype=np.int32)
    cv2.fillPoly(img, [pts_palm], (0, 160, 120))

    # Fingers (simple rectangles)
    fingers = [
        (cx-30, cy-55, cx-14, cy-20),
        (cx-12, cy-65, cx+2,  cy-20),
        (cx+4,  cy-65, cx+18, cy-20),
        (cx+20, cy-55, cx+36, cy-20),
        (cx-50, cy-10, cx-35, cy+15),  # thumb
    ]
    for x1, y1, x2, y2 in fingers:
        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 180, 140), -1)
        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 200, 160), 1)


if __name__ == "__main__":
    print("Generating TechBridge test sample images...")
    for args in SAMPLES:
        make_sample_image(*args)
    print(f"\nSuccess: {len(SAMPLES)} sample images created in: {SAMPLES_DIR}")
    print("You can now use Test Samples mode in TechBridge!")
