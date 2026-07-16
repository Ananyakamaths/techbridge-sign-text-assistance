# TechBridge — Inclusive Indian Sign Language Platform

**MVJ College of Engineering | Department of ISE | 2025–26**

> "Bridging the communication gap for the differently-abled through real-time hand gesture recognition."

---

## 👥 Team

| Name | USN |
|------|-----|
| Ananya Kamath S | 1MJ23IS006 |
| Gurudev S Hiremath | 1MJ23IS021 |
| Hema Sathvika V | 1MJ23IS027 |
| Eranna S Boodhihal | 1MJ23IS410 |

**Guide:** Prof. Anupama P, Asst. Professor, Dept. of ISE

---

## 🔧 Installation

```bash
cd TechBridge
pip install -r requirements.txt
```

## ▶️ Running the App

```bash
python main.py
```

---

## 🗂️ Modes

| Key | Mode | Description |
|-----|------|-------------|
| C | Camera Mode | Live real-time ISL gesture recognition |
| I | Image Upload | Load any photo — detects gesture from it |
| T | Test Samples | Browse pre-loaded ISL demo images |
| R | Train Mode | Record and train new ISL signs |
| H | History | View saved session logs |
| Q | Quit | Exit the application |

---

## 🤲 Supported ISL Vocabulary (~140+ signs)

- **Alphabet:** A–Z (26 letters)
- **Numbers:** 0–9
- **Greetings:** Hello, Goodbye, Thank You, Please, Sorry, Welcome, Good Morning, Good Night, How Are You, Fine
- **Family:** Mother, Father, Sister, Brother, Son, Daughter, Husband, Wife, Friend, Teacher, Doctor, Police
- **Actions:** Come, Go, Stop, Help, Eat, Drink, Sleep, Walk, Run, Talk, Write, Read, See, Listen, Give, Take, Love
- **Questions:** What, Where, When, How, Who, Why
- **Responses:** Yes, No, Maybe, I Don't Know, I Understand, Repeat
- **Places:** Home, School, Hospital, Market, Office, Temple, Station, Toilet, India
- **Colors:** Red, Blue, Green, Yellow, White, Black, Orange
- **Time:** Today, Yesterday, Tomorrow, Now, Morning, Afternoon, Evening, Night
- **Emergency:** I Love You, I Need Help, Call Police, I Am Hungry, I Am Thirsty, I Am Sick, Water, Food, Medicine, Emergency

---

## 🎮 Controls (Camera Mode)

| Key | Action |
|-----|--------|
| S | Toggle Voice On/Off |
| SPACE | Add current gesture to sentence |
| ENTER | Speak full sentence aloud |
| BACKSPACE | Undo last word |
| C | Clear sentence |
| M | Return to Menu |
| Q | Quit |

---

## 🧠 How It Works

```
Webcam Frame
    ↓
MediaPipe Hands (21 landmarks)
    ↓
Normalize Coordinates
    ↓
┌─────────────────────────────────┐
│ Rule-Based (fast, 10 gestures) │
│   +                             │
│ RandomForest ML Classifier      │
│   (A–Z, Numbers, 100+ Words)    │
└─────────────────────────────────┘
    ↓
Text Display (OpenCV UI)
    +
Voice Output (pyttsx3 TTS)
    +
CSV Session Log
```

---

## 📂 Project Structure

```
TechBridge/
├── main.py               ← Entry point
├── config.py             ← Constants & paths
├── isl_dictionary.py     ← 140+ ISL sign definitions
├── gesture_classifier.py ← Hybrid classifier
├── model_trainer.py      ← ML training utilities
├── tts_engine.py         ← Voice assistant
├── sentence_builder.py   ← Sentence accumulator
├── ui_overlay.py         ← Dark theme OpenCV UI
├── camera_mode.py        ← Live webcam mode
├── image_mode.py         ← Image upload mode
├── test_mode.py          ← Pre-loaded sample mode
├── training_mode.py      ← Custom sign training
├── history_viewer.py     ← Session log viewer
├── generate_samples.py   ← Creates test images
├── models/               ← Saved ML model files
├── training_data/        ← Landmark CSV dataset
├── test_samples/         ← Demo ISL images
├── session_logs/         ← Auto-saved session CSVs
└── requirements.txt
```

---

## 🚀 First Time Setup

1. Run `python generate_samples.py` — creates test images
2. Run `python main.py` — launch the app
3. Press **R** (Train Mode) to record ISL signs with your hand
4. After collecting signs, press **T** to train the model
5. Use **C** (Camera Mode) for live recognition!

---

## 💾 Session Logs

Every gesture you make is automatically saved to `session_logs/session_YYYY-MM-DD_HH-MM-SS.csv` with:
- Timestamp
- Gesture label
- Category
- Source (camera / image / test_sample)
- Confidence score
- Description

View your history anytime with the **H** key!

---

## 🔮 Future Enhancements

- Dynamic gesture recognition (motion sequences)
- Two-handed ISL sign support
- Mobile app version
- Real-time translation to multiple languages
- Integration with smart home devices
