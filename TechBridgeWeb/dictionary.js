/**
 * TechBridge — ISL Dictionary & Gesture Presets
 * ============================================
 * Contains:
 * 1. 140+ ISL dictionary entries (Alphabet, Numbers, Greetings, etc.)
 * 2. Visual presets of hand landmarks (21 points) for sign animations.
 */

const ISL_DICTIONARY = {
  // --- ALPHABET ---
  "A": { category: "Alphabet", description: "Closed fist, thumb resting beside index finger.", emoji: "🅰️" },
  "B": { category: "Alphabet", description: "Flat open hand, fingers together, thumb folded across palm.", emoji: "🅱️" },
  "C": { category: "Alphabet", description: "Curved hand forming a C-shape.", emoji: "©️" },
  "D": { category: "Alphabet", description: "Index finger extended upward, others touch thumb tip.", emoji: "👇" },
  "E": { category: "Alphabet", description: "All fingers curled tight, touching thumb tip.", emoji: "📧" },
  "F": { category: "Alphabet", description: "Index and thumb form circle, others extended.", emoji: "🎏" },
  "G": { category: "Alphabet", description: "Index and thumb point forward horizontally.", emoji: "🇬" },
  "H": { category: "Alphabet", description: "Index and middle extended sideways, others closed.", emoji: "🇭" },
  "I": { category: "Alphabet", description: "Pinky finger extended upward, others folded.", emoji: "ℹ️" },
  "J": { category: "Alphabet", description: "Pinky finger draws a J-curve in the air.", emoji: "🇯" },
  "K": { category: "Alphabet", description: "Index & middle extended up, thumb touches middle knuckle.", emoji: "🇰" },
  "L": { category: "Alphabet", description: "Index up, thumb extended sideways forming an L-shape.", emoji: "🇱" },
  "M": { category: "Alphabet", description: "Index, middle, and ring folded over the thumb.", emoji: "🇲" },
  "N": { category: "Alphabet", description: "Index and middle folded over the thumb.", emoji: "🇳" },
  "O": { category: "Alphabet", description: "Fingers curled to touch the thumb tip in an O-shape.", emoji: "🅾️" },
  "P": { category: "Alphabet", description: "Like K-sign, but pointed downward.", emoji: "🇵" },
  "Q": { category: "Alphabet", description: "Like G-sign, but pointed downward.", emoji: "🇶" },
  "R": { category: "Alphabet", description: "Index and middle fingers crossed.", emoji: "🇷" },
  "S": { category: "Alphabet", description: "Closed fist with thumb crossing over the fingers.", emoji: "🇸" },
  "T": { category: "Alphabet", description: "Thumb tucked between index & middle fingers.", emoji: "🇹" },
  "U": { category: "Alphabet", description: "Index and middle fingers extended straight up together.", emoji: "🇺" },
  "V": { category: "Alphabet", description: "Index and middle fingers extended and spread (Peace).", emoji: "✌️" },
  "W": { category: "Alphabet", description: "Index, middle, and ring extended and spread.", emoji: "🇼" },
  "X": { category: "Alphabet", description: "Index finger hooked, others folded.", emoji: "🇽" },
  "Y": { category: "Alphabet", description: "Thumb and pinky extended, others folded (Shaka).", emoji: "🤙" },
  "Z": { category: "Alphabet", description: "Index finger draws a Z-shape in the air.", emoji: "🇿" },

  // --- NUMBERS ---
  "0": { category: "Number", description: "Fingers forming an O shape.", emoji: "0️⃣" },
  "1": { category: "Number", description: "Index finger pointing up.", emoji: "1️⃣" },
  "2": { category: "Number", description: "Index and middle fingers up.", emoji: "2️⃣" },
  "3": { category: "Number", description: "Index, middle, and ring up.", emoji: "3️⃣" },
  "4": { category: "Number", description: "Four fingers extended upward, thumb tucked in.", emoji: "4️⃣" },
  "5": { category: "Number", description: "All five fingers extended wide.", emoji: "5️⃣" },
  "6": { category: "Number", description: "Pinky and thumb touching, index, middle, ring up.", emoji: "6️⃣" },
  "7": { category: "Number", description: "Ring finger and thumb touching, others up.", emoji: "7️⃣" },
  "8": { category: "Number", description: "Middle finger and thumb touching, others up.", emoji: "8️⃣" },
  "9": { category: "Number", description: "Index finger and thumb touching, others up.", emoji: "9️⃣" },

  // --- GREETINGS ---
  "Hello": { category: "Greetings", description: "Open wave from side to side.", emoji: "👋" },
  "Goodbye": { category: "Greetings", description: "Wave hand down flat.", emoji: "👋" },
  "Thank You": { category: "Greetings", description: "Flat hand moves from chin forward and down.", emoji: "🙏" },
  "Please": { category: "Greetings", description: "Circle flat hand over chest.", emoji: "🤲" },
  "Sorry": { category: "Greetings", description: "Rub fist on chest in circular motion.", emoji: "😔" },
  "Welcome": { category: "Greetings", description: "Bring open hands toward body.", emoji: "🤗" },
  "Good Morning": { category: "Greetings", description: "Good sign + right hand rising from flat left hand.", emoji: "🌅" },
  "Good Night": { category: "Greetings", description: "Good sign + right hand goes down behind left hand.", emoji: "🌙" },
  "How Are You": { category: "Greetings", description: "Hands in thumbs-up shape, roll outward.", emoji: "❓" },
  "Fine": { category: "Greetings", description: "Tap chest with thumb of open five-hand.", emoji: "👍" },

  // --- FAMILY ---
  "Mother": { category: "Family", description: "Tap chin twice with thumb of 'M' hand.", emoji: "👩" },
  "Father": { category: "Family", description: "Tap forehead twice with thumb of 'F' hand.", emoji: "👨" },
  "Sister": { category: "Family", description: "Tap cheek with index finger, then baby cradle.", emoji: "👧" },
  "Brother": { category: "Family", description: "Tap forehead, then baby cradle.", emoji: "👦" },
  "Friend": { category: "Family", description: "Clasp hands together and shake twice.", emoji: "🤝" },
  "Teacher": { category: "Family", description: "Hands near forehead, pinch twice, then flat hands down.", emoji: "👩‍🏫" },
  "Doctor": { category: "Family", description: "Tap right wrist pulse point with left index/middle.", emoji: "👨‍⚕️" },
  "Police": { category: "Family", description: "Tap left chest shoulder representing a badge.", emoji: "👮" },

  // --- ACTIONS ---
  "Come": { category: "Actions", description: "Beckon inward with index finger.", emoji: "👉" },
  "Go": { category: "Actions", description: "Point index finger away outward.", emoji: "👉" },
  "Stop": { category: "Actions", description: "Raise flat palm facing forward.", emoji: "✋" },
  "Help": { category: "Actions", description: "Place right closed fist on flat left palm and lift.", emoji: "🆘" },
  "Eat": { category: "Actions", description: "Bring pinched fingers to mouth twice.", emoji: "🍽️" },
  "Drink": { category: "Actions", description: "C-hand moves toward mouth like drinking.", emoji: "🥤" },
  "Sleep": { category: "Actions", description: "Close eyes, tilt head onto flat hands.", emoji: "😴" },
  "Walk": { category: "Actions", description: "Index & middle fingers walk on flat left hand.", emoji: "🚶" },
  "Run": { category: "Actions", description: "Hook index fingers and wiggle forward rapidly.", emoji: "🏃" },
  "Talk": { category: "Actions", description: "Open and close hand near mouth.", emoji: "🗣️" },
  "Write": { category: "Actions", description: "Pinch right hand and trace lines on left palm.", emoji: "✍️" },
  "Read": { category: "Actions", description: "V-hand scans over flat left hand.", emoji: "📖" },
  "See": { category: "Actions", description: "V-hand moves outward from eyes.", emoji: "👀" },
  "Listen": { category: "Actions", description: "Cup hand behind ear.", emoji: "👂" },
  "Wait": { category: "Actions", description: "Hold hands forward and wiggle fingers slowly.", emoji: "⏳" },
  "Give": { category: "Actions", description: "Move open hands from chest forward.", emoji: "🤲" },
  "Take": { category: "Actions", description: "Grab air and pull hand in close to body.", emoji: "✊" },

  // --- PLACES ---
  "Home": { category: "Places", description: "Form a roof shape with fingertips touching.", emoji: "🏠" },
  "School": { category: "Places", description: "Clap flat hands together horizontally twice.", emoji: "🏫" },
  "Hospital": { category: "Places", description: "Trace a cross (+) on upper left arm.", emoji: "🏥" },
  "Toilet": { category: "Places", description: "Shake 'T' hand side to side.", emoji: "🚽" },
  "India": { category: "Places", description: "Point to index finger in circular wheel motion.", emoji: "🇮🇳" },

  // --- EMERGENCY & PHRASES ---
  "Emergency": { category: "Emergency", description: "Shake 'E' hand rapidly in front of chest.", emoji: "🚨" },
  "Water": { category: "Emergency", description: "Tap index of 'W' hand to chin twice.", emoji: "💧" },
  "Food": { category: "Emergency", description: "Bring hand close to mouth, mimic eating.", emoji: "🍲" },
  "Medicine": { category: "Emergency", description: "Rub middle finger tip on left palm, then swallow.", emoji: "💊" },
  "I Love You": { category: "Emergency", description: "Extend thumb, index, and pinky (ILY gesture).", emoji: "❤️" },
  "I Need Help": { category: "Emergency", description: "Point to self, then raise fist on open palm.", emoji: "🆘" },
  "Call Police": { category: "Emergency", description: "Telephone hand sign + shoulder tap.", emoji: "📞" }
};

// Hand joint structure presets for rendering 2D skeleton signs
const SKELETON_PRESETS = {
  "default": [
    {x: 0.5, y: 0.8}, // Wrist (0)
    // Thumb
    {x: 0.4, y: 0.74}, {x: 0.33, y: 0.68}, {x: 0.28, y: 0.62}, {x: 0.24, y: 0.58},
    // Index
    {x: 0.42, y: 0.58}, {x: 0.38, y: 0.46}, {x: 0.35, y: 0.37}, {x: 0.33, y: 0.3},
    // Middle
    {x: 0.5, y: 0.55}, {x: 0.5, y: 0.42}, {x: 0.5, y: 0.32}, {x: 0.5, y: 0.23},
    // Ring
    {x: 0.58, y: 0.58}, {x: 0.62, y: 0.46}, {x: 0.65, y: 0.37}, {x: 0.67, y: 0.3},
    // Pinky
    {x: 0.65, y: 0.63}, {x: 0.72, y: 0.55}, {x: 0.77, y: 0.49}, {x: 0.82, y: 0.44}
  ],
  "Open Hand": [
    {x: 0.5, y: 0.8}, // Wrist (0)
    {x: 0.38, y: 0.76}, {x: 0.28, y: 0.7}, {x: 0.2, y: 0.65}, {x: 0.12, y: 0.6}, // Thumb
    {x: 0.42, y: 0.58}, {x: 0.38, y: 0.42}, {x: 0.35, y: 0.3}, {x: 0.32, y: 0.18}, // Index
    {x: 0.5, y: 0.56}, {x: 0.5, y: 0.38}, {x: 0.5, y: 0.25}, {x: 0.5, y: 0.12}, // Middle
    {x: 0.58, y: 0.58}, {x: 0.62, y: 0.42}, {x: 0.65, y: 0.3}, {x: 0.68, y: 0.18}, // Ring
    {x: 0.65, y: 0.64}, {x: 0.72, y: 0.52}, {x: 0.78, y: 0.42}, {x: 0.85, y: 0.32}  // Pinky
  ],
  "Fist": [
    {x: 0.5, y: 0.8}, // Wrist (0)
    {x: 0.42, y: 0.75}, {x: 0.35, y: 0.72}, {x: 0.32, y: 0.73}, {x: 0.35, y: 0.76}, // Thumb wrapped
    {x: 0.42, y: 0.62}, {x: 0.4, y: 0.68}, {x: 0.42, y: 0.71}, {x: 0.45, y: 0.69}, // Index folded
    {x: 0.5, y: 0.61}, {x: 0.5, y: 0.68}, {x: 0.5, y: 0.71}, {x: 0.48, y: 0.69}, // Middle folded
    {x: 0.58, y: 0.62}, {x: 0.6, y: 0.68}, {x: 0.58, y: 0.71}, {x: 0.55, y: 0.69}, // Ring folded
    {x: 0.64, y: 0.65}, {x: 0.66, y: 0.7}, {x: 0.64, y: 0.73}, {x: 0.61, y: 0.71}  // Pinky folded
  ],
  "Thumbs Up": [
    {x: 0.5, y: 0.8}, // Wrist (0)
    {x: 0.45, y: 0.72}, {x: 0.4, y: 0.65}, {x: 0.4, y: 0.54}, {x: 0.4, y: 0.44}, // Thumb up
    {x: 0.44, y: 0.65}, {x: 0.38, y: 0.68}, {x: 0.4, y: 0.71}, {x: 0.44, y: 0.7}, // Index folded
    {x: 0.5, y: 0.64}, {x: 0.46, y: 0.67}, {x: 0.48, y: 0.7}, {x: 0.5, y: 0.69}, // Middle folded
    {x: 0.56, y: 0.65}, {x: 0.52, y: 0.68}, {x: 0.54, y: 0.71}, {x: 0.56, y: 0.7}, // Ring folded
    {x: 0.62, y: 0.67}, {x: 0.58, y: 0.7}, {x: 0.6, y: 0.73}, {x: 0.62, y: 0.72}  // Pinky folded
  ],
  "Peace": [
    {x: 0.5, y: 0.8}, // Wrist (0)
    {x: 0.42, y: 0.75}, {x: 0.36, y: 0.73}, {x: 0.33, y: 0.74}, {x: 0.35, y: 0.77}, // Thumb folded
    {x: 0.43, y: 0.6}, {x: 0.38, y: 0.44}, {x: 0.34, y: 0.3}, {x: 0.3, y: 0.16}, // Index extended
    {x: 0.5, y: 0.6}, {x: 0.5, y: 0.42}, {x: 0.5, y: 0.27}, {x: 0.5, y: 0.12}, // Middle extended
    {x: 0.57, y: 0.63}, {x: 0.59, y: 0.7}, {x: 0.57, y: 0.73}, {x: 0.54, y: 0.71}, // Ring folded
    {x: 0.63, y: 0.66}, {x: 0.65, y: 0.72}, {x: 0.63, y: 0.75}, {x: 0.6, y: 0.73}  // Pinky folded
  ],
  "OK": [
    {x: 0.5, y: 0.8}, // Wrist (0)
    {x: 0.45, y: 0.74}, {x: 0.4, y: 0.68}, {x: 0.37, y: 0.63}, {x: 0.36, y: 0.59}, // Thumb tips touching index
    {x: 0.42, y: 0.6}, {x: 0.36, y: 0.56}, {x: 0.34, y: 0.57}, {x: 0.35, y: 0.59}, // Index touching thumb
    {x: 0.5, y: 0.58}, {x: 0.5, y: 0.42}, {x: 0.5, y: 0.3}, {x: 0.5, y: 0.18}, // Middle extended
    {x: 0.58, y: 0.6}, {x: 0.62, y: 0.45}, {x: 0.65, y: 0.32}, {x: 0.68, y: 0.2}, // Ring extended
    {x: 0.65, y: 0.64}, {x: 0.72, y: 0.52}, {x: 0.78, y: 0.4}, {x: 0.84, y: 0.28}  // Pinky extended
  ],
  "Rock": [
    {x: 0.5, y: 0.8}, // Wrist (0)
    {x: 0.42, y: 0.75}, {x: 0.36, y: 0.73}, {x: 0.33, y: 0.74}, {x: 0.35, y: 0.77}, // Thumb folded
    {x: 0.43, y: 0.6}, {x: 0.38, y: 0.44}, {x: 0.34, y: 0.3}, {x: 0.3, y: 0.16}, // Index extended
    {x: 0.5, y: 0.62}, {x: 0.48, y: 0.69}, {x: 0.5, y: 0.72}, {x: 0.52, y: 0.7}, // Middle folded
    {x: 0.57, y: 0.63}, {x: 0.55, y: 0.69}, {x: 0.57, y: 0.72}, {x: 0.59, y: 0.7}, // Ring folded
    {x: 0.64, y: 0.65}, {x: 0.72, y: 0.53}, {x: 0.78, y: 0.43}, {x: 0.84, y: 0.33}  // Pinky extended
  ]
};

// Export to window so it is accessible by app.js
window.ISL_DICTIONARY = ISL_DICTIONARY;
window.SKELETON_PRESETS = SKELETON_PRESETS;
