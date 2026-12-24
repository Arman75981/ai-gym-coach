# AI Real-time Gym Coach

A real-time, browser-based AI gym trainer that uses live webcam pose estimation, joint-angle form analysis, and proactive voice coaching to guide workouts—no external sensors or wearables required.

## Features

- **Integrated Landing Page** — Full-width dark landing screen inside the Streamlit UI showcasing supported exercises, the WebRTC pipeline, and direct launch into the app.
- **Real-Time Pose Detection** — Live skeleton overlay powered by **MediaPipe Pose Landmarker** (`pose_landmarker_full.task`) streamed over **WebRTC** (`streamlit-webrtc`).
- **Automated Rep & Set Tracking** — Counts reps, current-set progress, and completed sets against your workout plan in real time.
- **Proactive AI Voice Coaching** — Uses **Groq** (`qwen/qwen3.8-27b`) to generate short, encouraging coaching cues converted to MP3 audio with **gTTS** and auto-played with a 5-second cooldown.
- **Multi-User Workout History** — Simple username login wall with persistent **SQLite** storage (`data.db`) and daily aggregated history tables via **Pandas**.

## Supported Exercises & Metrics

| Exercise | Live Metrics Tracked | Form Checks |
| --- | --- | --- |
| **Squats** | Knee angle, back angle, depth status | Too shallow (`TOO HIGH`), leaning too far forward |
| **Push-ups** | Elbow angle, body alignment, hip position | Poor alignment, sagging or piked hips |
| **Biceps Curls (Dumbbell)** | Elbow angle, shoulder stability, swing detection | Torso swinging, elbow drifting |
| **Shoulder Press** | Elbow angle, arm extension, back arch | Slight or excessive lower-back arch |
| **Lunges** | Front knee angle, torso angle, balance status | Off-balance posture |

## Tech Stack

- **Frontend / Web App:** Streamlit (`1.54.0`), `streamlit-webrtc` (`0.64.5`), custom CSS & HTML (`st.html`)
- **Computer Vision:** MediaPipe Pose Landmarker, OpenCV, NumPy, PyAV
- **AI Voice Coaching:** Groq Python SDK (`qwen/qwen3.8-27b`), gTTS (`2.5.3`)
- **Data & Persistence:** SQLite3, Pandas (`2.2.3`)

## Project Structure

```text
ai-gym-coach/
├── LandingPage/                           # Standalone static landing page assets & Averta font
└── Main App/
    ├── main.py                            # Streamlit entry point & workout dashboard
    ├── requirements.txt                   # Python dependencies
    ├── packages.txt                       # System packages for Streamlit Cloud (Linux)
    ├── core/
    │   └── base_exercise.py               # Shared exercise base logic
    ├── detectors/                         # Joint-angle detectors (5 exercises)
    │   ├── squat.py
    │   ├── pushup.py
    │   ├── biceps_curl.py
    │   ├── shoulder_press.py
    │   └── lunges.py
    ├── ml_models/
    │   └── pose_landmarker_full.task      # MediaPipe pose landmarker model
    ├── services/
    │   ├── auth/login_wall.py             # Username login screen
    │   ├── coaching/                      # Groq LLM, gTTS & cooldown voice pipeline
    │   │   ├── llm.py
    │   │   ├── tts.py
    │   │   └── voice_pipeline.py
    │   ├── config/workout_config.py       # Exercise list, pose connections & LLM prompt
    │   ├── persistence/exercise_repository.py  # SQLite user & workout repository
    │   ├── state/session_defaults.py      # Streamlit session defaults
    │   ├── tracking/metrics.py            # WebRTC metric sync & event triggers
    │   ├── ui/
    │   │   ├── landing_page.py            # In-app landing page view
    │   │   └── style_loader.py            # CSS, font & WebRTC styling helpers
    │   └── vision/exercise_video_processor.py  # MediaPipe frame processor
    └── static/                            # App CSS & AdobeClean font
```

## Getting Started

### 1. Prerequisites

- **Python 3.11** (recommended for prebuilt MediaPipe Windows wheels)
- A working webcam
- *(Optional)* A **Groq API key** from [console.groq.com](https://console.groq.com) for AI voice coaching

### 2. Clone the Repository

```powershell
git clone https://github.com/Arman75981/ai-gym-coach.git
cd ai-gym-coach
```

### 3. Set Up Virtual Environment & Install Dependencies

Using `uv` (recommended) or `pip`:

```powershell
# Using Python 3.11
python -m venv venv
.\venv\Scripts\Activate.ps1

pip install -r "Main App\requirements.txt"
```

> **Windows / Python 3.11 Compatibility Note**
> - If `mediapipe==0.10.14` is unavailable on PyPI, install `mediapipe==0.10.21` instead.
> - Because `mediapipe==0.10.21` pins `numpy<2`, ensure `pyarrow` is a NumPy 1.x-compatible version (e.g., `pip install pyarrow==19.0.1`). Otherwise, Streamlit custom components (`streamlit-webrtc`) may fail with a misleading *"install PyArrow"* error.

### 4. Configure Groq API Key (for AI Voice Coaching)

Without an API key, the app still runs for pose detection, rep counting, and workout history, while voice coaching stays disabled.

Create `Main App/.streamlit/secrets.toml` (already ignored by `.gitignore`):

```toml
GROQ_API_KEY = "your_groq_api_key_here"
```

Or set it as an environment variable before launching:

```powershell
$env:GROQ_API_KEY = "your_groq_api_key_here"
```

### 5. Run the App

Run from inside the `Main App` directory so relative paths to `static/`, `ml_models/`, and `../LandingPage/fonts/` resolve properly:

```powershell
cd "Main App"
..\venv\Scripts\streamlit.exe run main.py
```

Open **http://localhost:8501** in your browser:

1. Click **Try It Live →** on the landing page.
2. Enter a username on the login screen.
3. Choose an exercise, sets, and reps per set in the sidebar, then click **Start Workout**.
4. Allow webcam access (and browser audio autoplay if you want to hear live AI coaching).

## Configuration Notes

- **Database:** Workout logs are stored locally in `Main App/data.db` (ignored by `.gitignore`).
- **Voice Cooldown:** Ongoing form-check voice cues are throttled to once every **5 seconds** in `services/coaching/voice_pipeline.py`; workout start, set completion, and workout completion events speak immediately.
- **LLM Model:** Uses `qwen/qwen3.8-27b` on Groq (`services/coaching/llm.py`). You can swap it for another active model available to your Groq account.

## Acknowledgements

Based on [shradha-khapra/ai-gym-coach](https://github.com/shradha-khapra/ai-gym-coach), extended with an integrated Streamlit landing page, updated Groq model support, and local Python 3.11 / NumPy 1.x setup fixes.
