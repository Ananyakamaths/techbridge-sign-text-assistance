/**
 * TechBridge — Main Application Logic
 * =================================
 */

// State variables
let activeTab = 'translate-workspace';
let cameraActive = false;
let videoElement = null;
let canvasElement = null;
let canvasCtx = null;
let handsTracker = null;
let cameraHelper = null;

// Classification & Sentence builder
let lastPrediction = "--";
let predictionHistory = [];
const CONFIRM_FRAMES = 8;
let sentenceWords = [];
let voiceEnabled = true;

// Custom training
let recordingCustom = false;
let captureSamples = [];
const TARGET_SAMPLES = 40;
let customSignLabel = "";
let customGesturesDB = JSON.parse(localStorage.getItem('tb_custom_gestures') || '{}');

// Text-to-sign Player
let playSequence = [];
let playIdx = 0;
let playerCanvas = null;
let playerCtx = null;
let playerInterval = null;
let currentPoseCoords = null;
let targetPoseCoords = null;
let transitionProgress = 0;

// Session History Logs
let sessionLogs = [];

// Speech Web APIs
const synth = window.speechSynthesis;
let SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
let recognition = null;
if (SpeechRecognition) {
  recognition = new SpeechRecognition();
  recognition.continuous = false;
  recognition.lang = 'en-IN';
  recognition.interimResults = false;
}

// ----------------- Initialization -----------------

window.addEventListener('DOMContentLoaded', () => {
  videoElement = document.getElementById('webcam-video');
  canvasElement = document.getElementById('overlay-canvas');
  canvasCtx = canvasElement.getContext('2d');

  playerCanvas = document.getElementById('sign-canvas');
  playerCtx = playerCanvas.getContext('2d');

  // Load UI dictionary cards
  loadDictionaryUI();
  updateTrainedClassesList();
  
  // Initialize speech recognition callbacks
  if (recognition) {
    recognition.onresult = (event) => {
      const text = event.results[0][0].transcript;
      document.getElementById('translate-text-input').value = text;
      translateTextToSigns();
    };
    recognition.onerror = (e) => console.log('Speech error:', e);
  }

  // Draw default static pose on player canvas
  drawStaticSkeleton(window.SKELETON_PRESETS.default, playerCtx, playerCanvas.width, playerCanvas.height);
  
  // Set canvas bounds relative to video size
  videoElement.addEventListener('loadedmetadata', () => {
    canvasElement.width = videoElement.videoWidth;
    canvasElement.height = videoElement.videoHeight;
  });

  // Try auto-start camera on load
  toggleCamera();
});

// Tab switcher
function switchTab(tabId) {
  document.querySelectorAll('.tab-content').forEach(el => el.classList.remove('active'));
  document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
  
  document.getElementById(tabId).classList.add('active');
  
  // Find button corresponding to tab
  const btnIdx = ['translate-workspace', 'dictionary-drawer', 'training-console', 'logs-tab'].indexOf(tabId);
  if (btnIdx !== -1) {
    document.querySelectorAll('.nav-tabs .tab-btn')[btnIdx].classList.add('active');
  }
}

// Camera Toggle
function toggleCamera() {
  const dot = document.getElementById('camera-status-dot');
  const text = document.getElementById('camera-status-text');

  if (cameraActive) {
    // Stop camera
    if (cameraHelper) {
      cameraHelper.stop();
    }
    cameraActive = false;
    dot.classList.remove('active');
    text.innerText = "Camera Off";
    document.getElementById('no-hand-overlay').style.display = 'flex';
  } else {
    // Hide uploaded image preview, show live webcam
    const imgPreview = document.getElementById('uploaded-image-preview');
    imgPreview.style.display = 'none';
    videoElement.style.display = 'block';
    
    // Mirror canvas & video back
    canvasElement.style.transform = 'scaleX(-1)';
    canvasElement.style.objectFit = 'cover';
    document.getElementById('active-mode-banner').innerText = "Sign to Text";

    // Restore canvas dimensions to webcam dimensions
    canvasElement.width = videoElement.videoWidth || 640;
    canvasElement.height = videoElement.videoHeight || 480;

    // Start camera
    initMediaPipe();
    cameraActive = true;
    dot.classList.add('active');
    text.innerText = "Camera Active";
  }
}

// MediaPipe Setup
function initMediaPipe() {
  if (handsTracker) {
    cameraHelper.start();
    return;
  }

  handsTracker = new Hands({
    locateFile: (file) => `https://cdn.jsdelivr.net/npm/@mediapipe/hands/${file}`
  });

  handsTracker.setOptions({
    maxNumHands: 1,
    modelComplexity: 1,
    minDetectionConfidence: 0.5,
    minTrackingConfidence: 0.5
  });

  handsTracker.onResults(onHandResults);

  cameraHelper = new Camera(videoElement, {
    onFrame: async () => {
      if (cameraActive) {
        await handsTracker.send({ image: videoElement });
      }
    },
    width: 640,
    height: 480
  });

  cameraHelper.start();
}

// ----------------- MediaPipe Callback & Classification -----------------

function onHandResults(results) {
  // Clear canvas overlay
  canvasCtx.clearRect(0, 0, canvasElement.width, canvasElement.height);

  if (results.multiHandLandmarks && results.multiHandLandmarks.length > 0) {
    document.getElementById('no-hand-overlay').style.display = 'none';
    const landmarks = results.multiHandLandmarks[0];

    // Draw hand skeleton
    drawHandSkeleton(landmarks);

    // Classify
    const featureVec = extractFeatureVector(landmarks);
    const classification = classifyGesture(landmarks, featureVec);
    
    // Capture training data if recording
    if (recordingCustom) {
      captureSample(featureVec);
    } else {
      processPrediction(classification.label, classification.confidence, classification.source);
    }
  } else {
    document.getElementById('no-hand-overlay').style.display = 'flex';
    document.getElementById('detected-gesture-label').innerText = "--";
    document.getElementById('detected-gesture-emoji').innerText = "";
    document.getElementById('detected-gesture-category').innerText = "--";
    document.getElementById('detected-gesture-conf').innerText = "0%";
    document.getElementById('detected-gesture-conf-bar').style.width = "0%";
    lastPrediction = "--";
    predictionHistory = [];
  }
}

// Drawing Hand Joint Overlay
function drawHandSkeleton(landmarks) {
  const CONNECTIONS = [
    [0,1],[1,2],[2,3],[3,4], // Thumb
    [0,5],[5,6],[6,7],[7,8], // Index
    [0,9],[9,10],[10,11],[11,12], // Middle
    [0,13],[13,14],[14,15],[15,16], // Ring
    [0,17],[17,18],[18,19],[19,20], // Pinky
    [5,9],[9,13],[13,17] // Palm
  ];

  const w = canvasElement.width;
  const h = canvasElement.height;

  // Draw lines
  canvasCtx.strokeStyle = '#8b5cf6';
  canvasCtx.lineWidth = 4;
  canvasCtx.lineCap = 'round';
  
  CONNECTIONS.forEach(([a, b]) => {
    canvasCtx.beginPath();
    canvasCtx.moveTo(landmarks[a].x * w, landmarks[a].y * h);
    canvasCtx.lineTo(landmarks[b].x * w, landmarks[b].y * h);
    canvasCtx.stroke();
  });

  // Draw joints
  landmarks.forEach((pt, idx) => {
    const isTip = [4, 8, 12, 16, 20].includes(idx);
    canvasCtx.fillStyle = isTip ? '#06b6d4' : '#8b5cf6';
    canvasCtx.beginPath();
    canvasCtx.arc(pt.x * w, pt.y * h, 6, 0, 2 * Math.PI);
    canvasCtx.fill();

    canvasCtx.strokeStyle = '#ffffff';
    canvasCtx.lineWidth = 1.5;
    canvasCtx.beginPath();
    canvasCtx.arc(pt.x * w, pt.y * h, 8, 0, 2 * Math.PI);
    canvasCtx.stroke();
  });
}

// Feature extraction: Scale-invariant distances from wrist (0) to all 20 other points
function extractFeatureVector(landmarks) {
  const wrist = landmarks[0];
  const middleMcp = landmarks[9];
  const refDist = Math.hypot(wrist.x - middleMcp.x, wrist.y - middleMcp.y);

  const features = [];
  for (let i = 1; i < 21; i++) {
    const pt = landmarks[i];
    const dist = Math.hypot(pt.x - wrist.x, pt.y - wrist.y);
    features.push(dist / (refDist || 1.0));
  }
  return features;
}

// Hand Classification
function classifyGesture(landmarks, featureVec) {
  // 1. Try Custom training database matches first (kNN)
  let bestCustomLabel = null;
  let minCustomDist = Infinity;

  Object.entries(customGesturesDB).forEach(([label, samples]) => {
    samples.forEach(sample => {
      let sumSq = 0;
      for (let i = 0; i < 20; i++) {
        sumSq += Math.pow(featureVec[i] - sample[i], 2);
      }
      const dist = Math.sqrt(sumSq);
      if (dist < minCustomDist) {
        minCustomDist = dist;
        bestCustomLabel = label;
      }
    });
  });

  // Strict match threshold for custom gestures
  if (minCustomDist < 0.16) {
    const confidence = Math.max(0.6, 1.0 - (minCustomDist / 0.16));
    return { label: bestCustomLabel, confidence: confidence, source: 'Custom DB' };
  }

  // 2. Fall back to robust heuristic classifier
  const fingerStates = getFingerStates(landmarks);
  const [thumb, index, middle, ring, pinky] = fingerStates;

  // Let's do heuristic checks
  // Open Hand / 5
  if (thumb && index && middle && ring && pinky) {
    return { label: 'Open Hand', confidence: 0.95, source: 'Heuristic' };
  }
  // Fist
  if (!index && !middle && !ring && !pinky) {
    // If thumb is folded close, it's a fist. Otherwise thumbs up
    const thumbDist = Math.hypot(landmarks[4].x - landmarks[9].x, landmarks[4].y - landmarks[9].y);
    if (thumbDist > 0.28) {
      return { label: 'Thumbs Up', confidence: 0.9, source: 'Heuristic' };
    }
    return { label: 'Fist', confidence: 0.92, source: 'Heuristic' };
  }
  // Peace / 2
  if (!thumb && index && middle && !ring && !pinky) {
    return { label: 'Peace', confidence: 0.92, source: 'Heuristic' };
  }
  // Pointing / 1
  if (!thumb && index && !middle && !ring && !pinky) {
    return { label: '1', confidence: 0.9, source: 'Heuristic' };
  }
  // OK
  const indexThumbDist = Math.hypot(landmarks[4].x - landmarks[8].x, landmarks[4].y - landmarks[8].y);
  if (indexThumbDist < 0.05 && middle && ring && pinky) {
    return { label: 'OK', confidence: 0.94, source: 'Heuristic' };
  }
  // Rock
  if (!thumb && index && !middle && !ring && pinky) {
    return { label: 'Rock', confidence: 0.92, source: 'Heuristic' };
  }
  // Shaka
  if (thumb && !index && !middle && !ring && pinky) {
    return { label: 'Shaka', confidence: 0.93, source: 'Heuristic' };
  }
  // ILY
  if (thumb && index && !middle && !ring && pinky) {
    return { label: 'I Love You', confidence: 0.91, source: 'Heuristic' };
  }

  return { label: 'Unknown', confidence: 0.0, source: '—' };
}

// Finger state resolver
function getFingerStates(landmarks) {
  // We compare tip y-coordinate with pip/mcp y-coordinate to check if extended
  const indexUp = landmarks[8].y < landmarks[6].y;
  const middleUp = landmarks[12].y < landmarks[10].y;
  const ringUp = landmarks[16].y < landmarks[14].y;
  const pinkyUp = landmarks[20].y < landmarks[18].y;

  // Thumb is horizontal so compare x-coordinate relative to index finger root
  // For hand palm facing camera, check thumb distance from MCP
  const thumbDist = Math.hypot(landmarks[4].x - landmarks[2].x, landmarks[4].y - landmarks[2].y);
  const thumbUp = thumbDist > 0.12;

  return [thumbUp, indexUp, middleUp, ringUp, pinkyUp];
}

// Smoothing predictions buffer
function processPrediction(label, confidence, source) {
  if (label === 'Unknown') return;

  predictionHistory.push(label);
  if (predictionHistory.length > CONFIRM_FRAMES) {
    predictionHistory.shift();
  }

  // Find majority vote
  const counts = {};
  let maxCount = 0;
  let winner = "";
  
  predictionHistory.forEach(lbl => {
    counts[lbl] = (counts[lbl] || 0) + 1;
    if (counts[lbl] > maxCount) {
      maxCount = counts[lbl];
      winner = lbl;
    }
  });

  if (maxCount >= CONFIRM_FRAMES * 0.7 && winner !== lastPrediction) {
    lastPrediction = winner;
    
    // Update visual components
    document.getElementById('detected-gesture-label').innerText = winner;
    const dictEntry = window.ISL_DICTIONARY[winner] || {};
    document.getElementById('detected-gesture-emoji').innerText = dictEntry.emoji || "🤲";
    document.getElementById('detected-gesture-category').innerText = dictEntry.category || source;
    document.getElementById('detected-gesture-conf').innerText = `${Math.round(confidence * 100)}%`;
    document.getElementById('detected-gesture-conf-bar').style.width = `${confidence * 100}%`;

    // Speak it
    speakText(winner);
    
    // Log to session history
    addLogEvent(winner, 'camera', confidence);

    // Auto-add common gestures into sentence builder
    if (winner !== "Fist" && winner !== "Unknown") {
      addToSentence(winner);
    }
  }
}

// ----------------- Sentence Accumulator -----------------

function addToSentence(word) {
  // Prevent duplicate additions in immediate succession
  if (sentenceWords[sentenceWords.length - 1] === word) return;
  
  sentenceWords.push(word);
  updateSentenceUI();
}

function undoLastWord() {
  const removed = sentenceWords.pop();
  if (removed) {
    speakText("Removed " + removed);
  }
  updateSentenceUI();
}

function clearSentence() {
  sentenceWords = [];
  updateSentenceUI();
}

function updateSentenceUI() {
  const sentence = sentenceWords.join(" ");
  document.getElementById('sentence-text').innerText = sentence || "--";
}

function speakSentence() {
  const text = sentenceWords.join(" ");
  if (text) {
    speakText(text);
    addLogEvent(text, 'sentence', 1.0);
  }
}

// ----------------- Text-to-Speech (Voice output) -----------------

function speakText(text) {
  if (!voiceEnabled || !synth) return;
  synth.cancel(); // Interrupt previous speech
  const utter = new SpeechSynthesisUtterance(text);
  utter.rate = 1.0;
  synth.speak(utter);
}

// ----------------- Speech-to-Text (Voice Input) -----------------

function listenToVoiceInput() {
  if (!recognition) {
    alert("Speech Recognition API is not supported on this browser. Try Chrome/Edge.");
    return;
  }
  
  speakText("Listening...");
  recognition.start();
}

// ----------------- Text-to-Sign Visualizer -----------------

function translateTextToSigns() {
  const textInput = document.getElementById('translate-text-input').value.trim();
  if (!textInput) return;

  synth.cancel(); // Silence voice

  // Tokenize text into words
  const words = textInput.toUpperCase().split(/\s+/);
  playSequence = [];

  words.forEach(word => {
    // If the word exists in the dictionary, add it as a sign card
    if (window.ISL_DICTIONARY[word]) {
      playSequence.push({
        label: word,
        desc: window.ISL_DICTIONARY[word].description,
        pose: window.SKELETON_PRESETS[word] || window.SKELETON_PRESETS.default
      });
    } else {
      // Spell it out letter by letter
      for (let char of word) {
        if (window.ISL_DICTIONARY[char]) {
          playSequence.push({
            label: char,
            desc: `Spelling letter: ${char}`,
            pose: window.SKELETON_PRESETS[char] || window.SKELETON_PRESETS.default
          });
        }
      }
    }
  });

  if (playSequence.length > 0) {
    playIdx = 0;
    playSignAnimation();
  }
}

function playSignAnimation() {
  if (playerInterval) clearInterval(playerInterval);

  const durationPerSign = 1800; // milliseconds
  const frameRate = 30; // FPS
  const totalFrames = (durationPerSign / 1000) * frameRate;
  let currentFrame = 0;

  // Initialize first pose coords
  currentPoseCoords = JSON.parse(JSON.stringify(window.SKELETON_PRESETS.default));

  playerInterval = setInterval(() => {
    const item = playSequence[playIdx];
    if (!item) {
      clearInterval(playerInterval);
      return;
    }

    // Set UI labels
    document.getElementById('player-sign-title').innerText = item.label;
    document.getElementById('player-sign-desc').innerText = item.desc;
    document.getElementById('player-seq-num').innerText = `${playIdx + 1}/${playSequence.length}`;

    // Target coordinates
    targetPoseCoords = item.pose;

    // Linear Interpolation (lerp) frame animation
    const lerpFactor = currentFrame / totalFrames;
    const interpolatedPose = currentPoseCoords.map((pt, i) => {
      const tgt = targetPoseCoords[i] || pt;
      return {
        x: pt.x + (tgt.x - pt.x) * lerpFactor,
        y: pt.y + (tgt.y - pt.y) * lerpFactor
      };
    });

    // Clear player canvas and draw hand skeleton
    playerCtx.clearRect(0, 0, playerCanvas.width, playerCanvas.height);
    drawStaticSkeleton(interpolatedPose, playerCtx, playerCanvas.width, playerCanvas.height);

    currentFrame++;

    if (currentFrame >= totalFrames) {
      // Transition finished. Move to next sign card.
      currentFrame = 0;
      currentPoseCoords = JSON.parse(JSON.stringify(targetPoseCoords));
      
      playIdx++;
      if (playIdx >= playSequence.length) {
        clearInterval(playerInterval);
      }
    }
  }, 1000 / frameRate);
}

function prevPlaySign() {
  if (playSequence.length === 0) return;
  if (playerInterval) clearInterval(playerInterval);
  playIdx = Math.max(0, playIdx - 1);
  showSignCard(playIdx);
}

function nextPlaySign() {
  if (playSequence.length === 0) return;
  if (playerInterval) clearInterval(playerInterval);
  playIdx = Math.min(playSequence.length - 1, playIdx + 1);
  showSignCard(playIdx);
}

function showSignCard(idx) {
  const item = playSequence[idx];
  if (!item) return;

  document.getElementById('player-sign-title').innerText = item.label;
  document.getElementById('player-sign-desc').innerText = item.desc;
  document.getElementById('player-seq-num').innerText = `${idx + 1}/${playSequence.length}`;

  playerCtx.clearRect(0, 0, playerCanvas.width, playerCanvas.height);
  drawStaticSkeleton(item.pose, playerCtx, playerCanvas.width, playerCanvas.height);
}

// 2D Skeleton renderer for player canvas
function drawStaticSkeleton(pose, ctx, w, h) {
  const CONNECTIONS = [
    [0,1],[1,2],[2,3],[3,4], // Thumb
    [0,5],[5,6],[6,7],[7,8], // Index
    [0,9],[9,10],[10,11],[11,12], // Middle
    [0,13],[13,14],[14,15],[15,16], // Ring
    [0,17],[17,18],[18,19],[19,20], // Pinky
    [5,9],[9,13],[13,17] // Palm
  ];

  ctx.strokeStyle = '#06b6d4';
  ctx.lineWidth = 5;
  ctx.lineCap = 'round';

  CONNECTIONS.forEach(([a, b]) => {
    const ptA = pose[a];
    const ptB = pose[b];
    if (ptA && ptB) {
      ctx.beginPath();
      ctx.moveTo(ptA.x * w, ptA.y * h);
      ctx.lineTo(ptB.x * w, ptB.y * h);
      ctx.stroke();
    }
  });

  pose.forEach((pt, idx) => {
    const isTip = [4, 8, 12, 16, 20].includes(idx);
    ctx.fillStyle = isTip ? '#fbbf24' : '#8b5cf6';
    ctx.beginPath();
    ctx.arc(pt.x * w, pt.y * h, 6, 0, 2 * Math.PI);
    ctx.fill();

    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.arc(pt.x * w, pt.y * h, 8, 0, 2 * Math.PI);
    ctx.stroke();
  });
}

// ----------------- Custom Sign Trainer -----------------

function startRecordingCustomSign() {
  const labelInput = document.getElementById('train-label-input').value.trim();
  if (!labelInput) {
    alert("Please enter a sign label first.");
    return;
  }

  customSignLabel = labelInput.toUpperCase();
  recordingCustom = true;
  captureSamples = [];
  
  const triggerBtn = document.getElementById('record-trigger-btn');
  triggerBtn.classList.add('recording');
  
  speakText(`Recording ${customSignLabel}. Keep your hand inside the frame.`);
}

function captureSample(featureVec) {
  if (captureSamples.length >= TARGET_SAMPLES) {
    recordingCustom = false;
    document.getElementById('record-trigger-btn').classList.remove('recording');

    // Save to Local DB
    if (!customGesturesDB[customSignLabel]) {
      customGesturesDB[customSignLabel] = [];
    }
    // Append newly captured samples
    customGesturesDB[customSignLabel] = customGesturesDB[customSignLabel].concat(captureSamples);
    localStorage.setItem('tb_custom_gestures', JSON.stringify(customGesturesDB));

    speakText(`Recorded ${customSignLabel} successfully.`);
    updateTrainedClassesList();
    return;
  }

  captureSamples.push(featureVec);
  document.getElementById('capture-progress').innerText = `${captureSamples.length} / ${TARGET_SAMPLES} Frames`;
}

function clearCustomSigns() {
  customGesturesDB = {};
  localStorage.removeItem('tb_custom_gestures');
  updateTrainedClassesList();
  speakText("Cleared all custom signs.");
}

function updateTrainedClassesList() {
  const container = document.getElementById('trained-classes-list');
  const classes = Object.keys(customGesturesDB);
  if (classes.length === 0) {
    container.innerText = "No custom signs recorded yet.";
    return;
  }

  container.innerHTML = classes.map(c => {
    const cnt = customGesturesDB[c].length;
    return `<div style="display: flex; justify-content: space-between; padding: 4px 0; border-bottom: 1px solid rgba(255,255,255,0.03);">
              <span>🎯 ${c}</span>
              <span style="color: var(--accent-secondary); font-weight:600;">${cnt} samples</span>
            </div>`;
  }).join("");
}

// ----------------- Dictionary UI -----------------

function loadDictionaryUI() {
  const grid = document.getElementById('dictionary-grid-container');
  grid.innerHTML = "";

  Object.entries(window.ISL_DICTIONARY).forEach(([label, info]) => {
    const card = document.createElement('div');
    card.className = 'dict-card';
    card.dataset.category = info.category.toLowerCase();
    card.dataset.label = label.toLowerCase();
    card.onclick = () => {
      // Set to translate player
      document.getElementById('translate-text-input').value = label;
      switchTab('translate-workspace');
      translateTextToSigns();
    };

    card.innerHTML = `
      <div class="dict-emoji">${info.emoji}</div>
      <div class="dict-label">${label}</div>
      <div class="dict-category">${info.category}</div>
    `;
    grid.appendChild(card);
  });
}

function filterDictionary() {
  const searchVal = document.getElementById('dict-search-input').value.toLowerCase();
  document.querySelectorAll('.dict-card').forEach(card => {
    const matchesSearch = card.dataset.label.includes(searchVal);
    card.style.display = matchesSearch ? 'flex' : 'none';
  });
}

function filterCategory(cat, chip) {
  document.querySelectorAll('.filter-chip').forEach(el => el.classList.remove('active'));
  chip.classList.add('active');

  document.querySelectorAll('.dict-card').forEach(card => {
    if (cat === 'all' || card.dataset.category === cat) {
      card.style.display = 'flex';
    } else {
      card.style.display = 'none';
    }
  });
}

// ----------------- Session Logging -----------------

function addLogEvent(gesture, source, confidence) {
  const time = new Date().toLocaleTimeString();
  const log = {
    time: time,
    gesture: gesture,
    source: source,
    confidence: `${Math.round(confidence * 100)}%`
  };
  sessionLogs.push(log);

  // Prepend to UI table
  const tbody = document.getElementById('history-logs-tbody');
  const tr = document.createElement('tr');
  tr.innerHTML = `
    <td>${log.time}</td>
    <td style="font-weight:600; color: var(--gold);">${log.gesture}</td>
    <td><span class="badge ${log.source}">${log.source}</span></td>
    <td style="color: var(--success);">${log.confidence}</td>
  `;
  tbody.insertBefore(tr, tbody.firstChild);
}

function exportHistoryLogs() {
  if (sessionLogs.length === 0) {
    alert("No session logs recorded yet.");
    return;
  }

  let csvContent = "data:text/csv;charset=utf-8,Time,Gesture,Source,Confidence\n";
  sessionLogs.forEach(row => {
    csvContent += `"${row.time}","${row.gesture}","${row.source}","${row.confidence}"\n`;
  });

  const encodedUri = encodeURI(csvContent);
  const link = document.createElement("a");
  link.setAttribute("href", encodedUri);
  link.setAttribute("download", `session_history_${Date.now()}.csv`);
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
}

// ----------------- Static Image Upload Processing -----------------

function triggerImageUpload() {
  document.getElementById('image-upload-input').click();
}

function handleImageUpload(event) {
  const file = event.target.files[0];
  if (!file) return;

  // Turn off live camera
  if (cameraActive) {
    toggleCamera();
  }

  const reader = new FileReader();
  reader.onload = function(e) {
    const imgPreview = document.getElementById('uploaded-image-preview');
    imgPreview.src = e.target.result;
    imgPreview.style.display = 'block';
    videoElement.style.display = 'none';

    // Un-mirror canvas & image preview for static file
    canvasElement.style.transform = 'scaleX(1)';
    canvasElement.style.objectFit = 'contain';
    imgPreview.style.transform = 'scaleX(1)';

    document.getElementById('active-mode-banner').innerText = "Image Mode";

    // Initialize MediaPipe if needed
    initMediaPipe();

    imgPreview.onload = async function() {
      // Set canvas resolution to natural resolution of the image
      canvasElement.width = imgPreview.naturalWidth;
      canvasElement.height = imgPreview.naturalHeight;

      // Process static image in MediaPipe
      await handsTracker.send({ image: imgPreview });
    };
  };
  reader.readAsDataURL(file);
}
