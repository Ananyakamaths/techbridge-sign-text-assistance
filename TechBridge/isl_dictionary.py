"""
ISL Dictionary
==============
Complete Indian Sign Language dictionary with 140+ entries:
- Alphabet A-Z
- Numbers 0-9
- Common ISL words and phrases

Each entry: { label, description, category, emoji }
"""

ISL_DICTIONARY = {

    # ── Alphabet ──────────────────────────────────────────────────────────────
    "A": {"description": "Letter A — closed fist, thumb beside index finger", "category": "Alphabet", "emoji": "🅰️"},
    "B": {"description": "Letter B — fingers flat, thumb tucked in", "category": "Alphabet", "emoji": "🅱️"},
    "C": {"description": "Letter C — curved hand forming C shape", "category": "Alphabet", "emoji": "©️"},
    "D": {"description": "Letter D — index finger points up, thumb touches middle tip", "category": "Alphabet", "emoji": "🔡"},
    "E": {"description": "Letter E — fingers bent down, thumb tucked", "category": "Alphabet", "emoji": "🔡"},
    "F": {"description": "Letter F — index & thumb circle, others extended", "category": "Alphabet", "emoji": "🔡"},
    "G": {"description": "Letter G — index & thumb point forward horizontally", "category": "Alphabet", "emoji": "🔡"},
    "H": {"description": "Letter H — index & middle extended, pointing sideways", "category": "Alphabet", "emoji": "🔡"},
    "I": {"description": "Letter I — pinky extended, others folded", "category": "Alphabet", "emoji": "🔡"},
    "J": {"description": "Letter J — pinky traces J shape in air", "category": "Alphabet", "emoji": "🔡"},
    "K": {"description": "Letter K — index & middle up, thumb between them", "category": "Alphabet", "emoji": "🔡"},
    "L": {"description": "Letter L — index up, thumb out (L-shape)", "category": "Alphabet", "emoji": "🔡"},
    "M": {"description": "Letter M — three fingers over thumb", "category": "Alphabet", "emoji": "🔡"},
    "N": {"description": "Letter N — two fingers over thumb", "category": "Alphabet", "emoji": "🔡"},
    "O": {"description": "Letter O — all fingers form circle with thumb", "category": "Alphabet", "emoji": "🔡"},
    "P": {"description": "Letter P — like K but pointing down", "category": "Alphabet", "emoji": "🔡"},
    "Q": {"description": "Letter Q — like G but pointing down", "category": "Alphabet", "emoji": "🔡"},
    "R": {"description": "Letter R — crossed index & middle fingers", "category": "Alphabet", "emoji": "🔡"},
    "S": {"description": "Letter S — closed fist, thumb over fingers", "category": "Alphabet", "emoji": "🔡"},
    "T": {"description": "Letter T — thumb between index & middle", "category": "Alphabet", "emoji": "🔡"},
    "U": {"description": "Letter U — index & middle extended together", "category": "Alphabet", "emoji": "🔡"},
    "V": {"description": "Letter V — index & middle spread apart (peace)", "category": "Alphabet", "emoji": "✌️"},
    "W": {"description": "Letter W — index, middle & ring extended spread", "category": "Alphabet", "emoji": "🔡"},
    "X": {"description": "Letter X — index finger bent like hook", "category": "Alphabet", "emoji": "🔡"},
    "Y": {"description": "Letter Y — thumb & pinky extended (shaka)", "category": "Alphabet", "emoji": "🤙"},
    "Z": {"description": "Letter Z — index traces Z shape in air", "category": "Alphabet", "emoji": "🔡"},

    # ── Numbers ───────────────────────────────────────────────────────────────
    "0":  {"description": "Number 0 — fingers form O-shape", "category": "Number", "emoji": "0️⃣"},
    "1":  {"description": "Number 1 — index finger points up", "category": "Number", "emoji": "1️⃣"},
    "2":  {"description": "Number 2 — index & middle finger up", "category": "Number", "emoji": "2️⃣"},
    "3":  {"description": "Number 3 — index, middle & ring up", "category": "Number", "emoji": "3️⃣"},
    "4":  {"description": "Number 4 — four fingers extended, thumb in", "category": "Number", "emoji": "4️⃣"},
    "5":  {"description": "Number 5 — all five fingers extended", "category": "Number", "emoji": "5️⃣"},
    "6":  {"description": "Number 6 — pinky & thumb connect, others out", "category": "Number", "emoji": "6️⃣"},
    "7":  {"description": "Number 7 — ring & thumb connect, others out", "category": "Number", "emoji": "7️⃣"},
    "8":  {"description": "Number 8 — middle & thumb connect, others out", "category": "Number", "emoji": "8️⃣"},
    "9":  {"description": "Number 9 — index & thumb connect, others out", "category": "Number", "emoji": "9️⃣"},

    # ── Greetings ─────────────────────────────────────────────────────────────
    "Hello":        {"description": "Open palm wave — universal greeting", "category": "Greetings", "emoji": "👋"},
    "Goodbye":      {"description": "Wave hand side-to-side farewell", "category": "Greetings", "emoji": "🫶"},
    "Thank You":    {"description": "Flat hand moves from chin forward", "category": "Greetings", "emoji": "🙏"},
    "Please":       {"description": "Circular motion on chest with flat hand", "category": "Greetings", "emoji": "🤲"},
    "Sorry":        {"description": "Fist circles over chest area", "category": "Greetings", "emoji": "😔"},
    "Welcome":      {"description": "Both arms open outward in welcoming gesture", "category": "Greetings", "emoji": "🤗"},
    "Good Morning": {"description": "Hand rises like sun, then open palm", "category": "Greetings", "emoji": "🌅"},
    "Good Night":   {"description": "Hand descends, then closed palm (sleep)", "category": "Greetings", "emoji": "🌙"},
    "How Are You":  {"description": "Bent fingers at chest, twist outward", "category": "Greetings", "emoji": "🤔"},
    "Fine":         {"description": "Thumb up with slight nod", "category": "Greetings", "emoji": "👍"},

    # ── Family ────────────────────────────────────────────────────────────────
    "Mother":   {"description": "Thumb touches chin — dominant female root sign", "category": "Family", "emoji": "👩"},
    "Father":   {"description": "Thumb touches forehead — dominant male root sign", "category": "Family", "emoji": "👨"},
    "Sister":   {"description": "L-hand from cheek, then beside other hand", "category": "Family", "emoji": "👧"},
    "Brother":  {"description": "L-hand from forehead, then beside other hand", "category": "Family", "emoji": "👦"},
    "Son":      {"description": "Male sign + baby rocking", "category": "Family", "emoji": "👶"},
    "Daughter": {"description": "Female sign + baby rocking", "category": "Family", "emoji": "👧"},
    "Husband":  {"description": "Male sign + marriage clasp", "category": "Family", "emoji": "🤵"},
    "Wife":     {"description": "Female sign + marriage clasp", "category": "Family", "emoji": "👰"},
    "Friend":   {"description": "Hooked index fingers interlock twice", "category": "Family", "emoji": "🤝"},
    "Teacher":  {"description": "Both hands flat, push forward from forehead", "category": "Family", "emoji": "👩‍🏫"},
    "Doctor":   {"description": "D-hand taps inside wrist (pulse check)", "category": "Family", "emoji": "👨‍⚕️"},
    "Police":   {"description": "C-hand badge tapped to chest", "category": "Family", "emoji": "👮"},
    "Baby":     {"description": "Arms cradled and rocked", "category": "Family", "emoji": "👶"},

    # ── Actions ───────────────────────────────────────────────────────────────
    "Come":     {"description": "Index finger curls inward beckoning", "category": "Actions", "emoji": "🫵"},
    "Go":       {"description": "Index finger points and moves forward", "category": "Actions", "emoji": "👉"},
    "Stop":     {"description": "Flat palm faces forward sharply", "category": "Actions", "emoji": "✋"},
    "Help":     {"description": "Fist on open palm, both lift together", "category": "Actions", "emoji": "🆘"},
    "Eat":      {"description": "Fingertips touch mouth repeatedly", "category": "Actions", "emoji": "🍽️"},
    "Drink":    {"description": "C-hand tips toward mouth like drinking", "category": "Actions", "emoji": "🥤"},
    "Sleep":    {"description": "Hand tilts to cheek, eyes close sign", "category": "Actions", "emoji": "😴"},
    "Walk":     {"description": "Bent fingers alternate moving forward", "category": "Actions", "emoji": "🚶"},
    "Run":      {"description": "L-hands hook and move rapidly forward", "category": "Actions", "emoji": "🏃"},
    "Talk":     {"description": "Index at mouth, opens and closes", "category": "Actions", "emoji": "🗣️"},
    "Write":    {"description": "Pinch fingers write on open palm", "category": "Actions", "emoji": "✍️"},
    "Read":     {"description": "V-hand scans over open palm like reading", "category": "Actions", "emoji": "📖"},
    "See":      {"description": "V-hand from eyes pointing outward", "category": "Actions", "emoji": "👀"},
    "Listen":   {"description": "Index finger cups behind ear", "category": "Actions", "emoji": "👂"},
    "Wait":     {"description": "Both hands open, palms up, fingers wiggle", "category": "Actions", "emoji": "⏳"},
    "Open":     {"description": "Both flat palms swing open outward", "category": "Actions", "emoji": "🔓"},
    "Close":    {"description": "Both palms swing closed together", "category": "Actions", "emoji": "🔒"},
    "Give":     {"description": "Flat hand pushes outward toward receiver", "category": "Actions", "emoji": "🤲"},
    "Take":     {"description": "Grasping hand pulls inward", "category": "Actions", "emoji": "✊"},
    "Buy":      {"description": "Flat hand from palm outward (payment gesture)", "category": "Actions", "emoji": "💰"},
    "Sit":      {"description": "Bent V-fingers on flat opposite hand", "category": "Actions", "emoji": "🪑"},
    "Stand":    {"description": "V-fingers stand upright on palm", "category": "Actions", "emoji": "🧍"},
    "Love":     {"description": "Both arms cross over chest (self-hug)", "category": "Actions", "emoji": "❤️"},

    # ── Questions ─────────────────────────────────────────────────────────────
    "What":     {"description": "Index taps opposite open palm side to side", "category": "Questions", "emoji": "❓"},
    "Where":    {"description": "Index finger waggles side-to-side", "category": "Questions", "emoji": "📍"},
    "When":     {"description": "Index circles around upright index finger", "category": "Questions", "emoji": "⏰"},
    "How":      {"description": "Both bent hands knuckles touching, roll forward", "category": "Questions", "emoji": "🤷"},
    "Who":      {"description": "Index finger circles around lips", "category": "Questions", "emoji": "👤"},
    "Why":      {"description": "Middle finger bent from forehead moves forward", "category": "Questions", "emoji": "🤔"},

    # ── Responses ─────────────────────────────────────────────────────────────
    "Yes":          {"description": "Fist nods up and down like a head nod", "category": "Responses", "emoji": "✅"},
    "No":           {"description": "Index & middle close against thumb quickly", "category": "Responses", "emoji": "❌"},
    "Maybe":        {"description": "Flat hand rocks side to side", "category": "Responses", "emoji": "🤷"},
    "I Don't Know": {"description": "Both shoulders shrug, palms up", "category": "Responses", "emoji": "🤷‍♂️"},
    "I Understand": {"description": "Index at temple then points forward", "category": "Responses", "emoji": "💡"},
    "Repeat":       {"description": "Index finger traces circle in air", "category": "Responses", "emoji": "🔁"},

    # ── Places ────────────────────────────────────────────────────────────────
    "Home":         {"description": "Fingertips tap cheek then flat hand taps", "category": "Places", "emoji": "🏠"},
    "School":       {"description": "Flat palm taps flat palm twice (clapping)", "category": "Places", "emoji": "🏫"},
    "Hospital":     {"description": "H-hand traces cross on upper arm", "category": "Places", "emoji": "🏥"},
    "Market":       {"description": "Open bent hands shake at wrists", "category": "Places", "emoji": "🛒"},
    "Office":       {"description": "O-hand taps flat palm twice", "category": "Places", "emoji": "🏢"},
    "Temple":       {"description": "T-hand taps other fist", "category": "Places", "emoji": "🛕"},
    "Station":      {"description": "Index H-hands, move like train wheels", "category": "Places", "emoji": "🚉"},
    "Toilet":       {"description": "T-hand shakes back and forth", "category": "Places", "emoji": "🚽"},
    "India":        {"description": "Middle finger bent touches chest twice", "category": "Places", "emoji": "🇮🇳"},
    "Delhi":        {"description": "D-hand circles over lips", "category": "Places", "emoji": "🏙️"},

    # ── Colors ────────────────────────────────────────────────────────────────
    "Red":      {"description": "Index finger brushes down lips (lip color)", "category": "Colors", "emoji": "🔴"},
    "Blue":     {"description": "B-hand shakes slightly", "category": "Colors", "emoji": "🔵"},
    "Green":    {"description": "G-hand shakes slightly", "category": "Colors", "emoji": "🟢"},
    "Yellow":   {"description": "Y-hand shakes slightly", "category": "Colors", "emoji": "🟡"},
    "White":    {"description": "Flat hand pulls from chest outward", "category": "Colors", "emoji": "⬜"},
    "Black":    {"description": "Index finger draws across forehead", "category": "Colors", "emoji": "⬛"},
    "Orange":   {"description": "C-hand squeezes like an orange", "category": "Colors", "emoji": "🟠"},

    # ── Time ──────────────────────────────────────────────────────────────────
    "Today":        {"description": "Both Y-hands drop downward together", "category": "Time", "emoji": "📅"},
    "Yesterday":    {"description": "Thumb moves back over shoulder", "category": "Time", "emoji": "⬅️"},
    "Tomorrow":     {"description": "Thumb moves forward from cheek", "category": "Time", "emoji": "➡️"},
    "Now":          {"description": "Both bent hands drop sharply down", "category": "Time", "emoji": "⏱️"},
    "Morning":      {"description": "Arm rises like sun at horizon", "category": "Time", "emoji": "🌄"},
    "Afternoon":    {"description": "Forearm angled flat like midday sun", "category": "Time", "emoji": "☀️"},
    "Evening":      {"description": "Arm tilts down to side", "category": "Time", "emoji": "🌆"},
    "Night":        {"description": "Bent hand arcs down over other arm", "category": "Time", "emoji": "🌃"},
    "Monday":       {"description": "M-hand circles", "category": "Time", "emoji": "📆"},
    "Sunday":       {"description": "Both open hands circle outward", "category": "Time", "emoji": "📆"},

    # ── Emergency / Important ─────────────────────────────────────────────────
    "I Love You":   {"description": "Thumb, index & pinky extended (ILY sign)", "category": "Important", "emoji": "🤟"},
    "I Need Help":  {"description": "Fist on palm + raised/lifted together", "category": "Important", "emoji": "🆘"},
    "Call Police":  {"description": "Y-hand (phone) then C-hand badge on chest", "category": "Important", "emoji": "🚨"},
    "I Am Hungry":  {"description": "C-hand moves down from throat to stomach", "category": "Important", "emoji": "😋"},
    "I Am Thirsty": {"description": "Index traces down throat", "category": "Important", "emoji": "🥤"},
    "I Am Sick":    {"description": "Middle fingers touch forehead & stomach", "category": "Important", "emoji": "🤒"},
    "Water":        {"description": "W-hand taps mouth/chin twice", "category": "Important", "emoji": "💧"},
    "Food":         {"description": "Fingertips tap mouth twice", "category": "Important", "emoji": "🍲"},
    "Medicine":     {"description": "Middle finger rubs on opposite palm", "category": "Important", "emoji": "💊"},
    "Emergency":    {"description": "E-hand shakes rapidly side-to-side", "category": "Important", "emoji": "🚨"},
    "Pain":         {"description": "Both index fingers point at each other, twist", "category": "Important", "emoji": "😣"},
    "Danger":       {"description": "D-hand taps other fist, alarmed expression", "category": "Important", "emoji": "⚠️"},

    # ── Foundational / Rule-Based ─────────────────────────────────────────────
    "Fist":         {"description": "All fingers folded into fist — Stop/No", "category": "Basic", "emoji": "✊"},
    "Open Hand":    {"description": "All fingers extended — Five/Hello", "category": "Basic", "emoji": "🖐️"},
    "Thumbs Up":    {"description": "Thumb up — Yes/Good/Agree", "category": "Basic", "emoji": "👍"},
    "Thumbs Down":  {"description": "Thumb down — No/Bad/Disagree", "category": "Basic", "emoji": "👎"},
    "OK":           {"description": "Thumb & index form circle — Okay/Perfect", "category": "Basic", "emoji": "👌"},
    "Rock":         {"description": "Index & pinky extended — Rock On", "category": "Basic", "emoji": "🤘"},
    "Peace":        {"description": "Index & middle spread — Peace/Two", "category": "Basic", "emoji": "✌️"},
    "Pointing":     {"description": "Index finger extended — Look/Attention", "category": "Basic", "emoji": "☝️"},
    "ILY Sign":     {"description": "Thumb+Index+Pinky extended — I Love You", "category": "Basic", "emoji": "🤟"},
    "Shaka":        {"description": "Thumb & pinky extended — Hang Loose/Call Me", "category": "Basic", "emoji": "🤙"},
}

# All categories for filtering
CATEGORIES = sorted(set(v["category"] for v in ISL_DICTIONARY.values()))

def get_by_category(category: str) -> dict:
    return {k: v for k, v in ISL_DICTIONARY.items() if v["category"] == category}

def get_all_labels() -> list:
    return sorted(ISL_DICTIONARY.keys())

def get_info(label: str) -> dict:
    return ISL_DICTIONARY.get(label, {
        "description": "Unknown sign", "category": "Unknown", "emoji": "❓"
    })
