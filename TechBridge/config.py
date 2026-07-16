"""
TechBridge Configuration
========================
Central configuration for colors, paths, timing, and UI constants.
"""

import os

# ─── Paths ────────────────────────────────────────────────────────────────────
BASE_DIR        = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH      = os.path.join(BASE_DIR, "models", "isl_model.pkl")
LABEL_PATH      = os.path.join(BASE_DIR, "models", "isl_labels.pkl")
TRAIN_DATA_PATH = os.path.join(BASE_DIR, "training_data", "landmarks.csv")
SESSION_LOG_DIR = os.path.join(BASE_DIR, "session_logs")
TEST_SAMPLES_DIR= os.path.join(BASE_DIR, "test_samples")

# Ensure directories exist
for d in [os.path.join(BASE_DIR, "models"),
          os.path.join(BASE_DIR, "training_data"),
          SESSION_LOG_DIR, TEST_SAMPLES_DIR]:
    os.makedirs(d, exist_ok=True)

# ─── Camera ───────────────────────────────────────────────────────────────────
CAMERA_INDEX    = 0
FRAME_WIDTH     = 1280
FRAME_HEIGHT    = 720

# ─── UI Colors (BGR) ──────────────────────────────────────────────────────────
CLR_BG          = (18,  18,  18)    # near-black background
CLR_PANEL       = (28,  28,  40)    # dark panel
CLR_ACCENT      = (0,   200, 160)   # teal accent
CLR_ACCENT2     = (120, 60,  220)   # purple accent
CLR_WHITE       = (240, 240, 240)
CLR_GRAY        = (120, 120, 120)
CLR_WARN        = (0,   140, 255)   # orange warning
CLR_SUCCESS     = (50,  200, 80)    # green success
CLR_ERROR       = (60,  60,  200)   # red error
CLR_YELLOW      = (0,   220, 220)   # yellow highlight
CLR_GOLD        = (0,   180, 255)   # gold

# ─── UI Layout ────────────────────────────────────────────────────────────────
SIDEBAR_W       = 400               # right sidebar width
HEADER_H        = 70                # top header height
FOOTER_H        = 60                # bottom footer height

# ─── Gesture / TTS ────────────────────────────────────────────────────────────
TTS_DEBOUNCE_SEC    = 2.0           # seconds before repeating same gesture TTS
GESTURE_CONFIRM_FRAMES = 12         # frames a gesture must hold to be confirmed
MIN_DETECTION_CONF  = 0.7
MIN_TRACKING_CONF   = 0.6
MAX_HANDS           = 2

# ─── Sentence builder ─────────────────────────────────────────────────────────
SENTENCE_PAUSE_SEC  = 2.5           # auto-add to sentence after this idle time
MAX_SENTENCE_WORDS  = 20

# ─── Training ─────────────────────────────────────────────────────────────────
TRAINING_SAMPLES    = 60            # samples to collect per gesture class

# ─── App modes ────────────────────────────────────────────────────────────────
MODE_MENU       = "menu"
MODE_CAMERA     = "camera"
MODE_IMAGE      = "image"
MODE_TEST       = "test"
MODE_TRAIN      = "train"
MODE_HISTORY    = "history"
