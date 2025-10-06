# Emotion-Based Study Companion

## Overview
A fullstack Python application with a Streamlit UI that helps students by detecting emotions via face and voice analysis, providing smart study suggestions, managing study schedules with a Pomodoro timer, and offering AI-powered Q&A for study notes.

## Features
- Face Emotion Detection using OpenCV and DeepFace
- Voice Tone Analysis using SpeechRecognition and Librosa
- Smart Suggestions based on detected moods
- Study Scheduler with SQLite3 and Pomodoro Timer
- AI Q&A Helper using Transformers or Rule-based fallback
- Mood History Logging and Visualization with Matplotlib

## Tech Stack
- Frontend/UI: Streamlit
- Face Detection: opencv-python, deepface
- Voice Analysis: speech_recognition, librosa
- AI Helper: transformers
- Database: sqlite3
- Charts: matplotlib
- Other: numpy, scipy

## Setup Instructions
1. Clone or download the project.
2. It is recommended to use Python 3.10 or 3.9 for compatibility with TensorFlow and DeepFace.
3. Install dependencies: `pip install -r requirements.txt`
4. Initialize the database: `python init_db.py`
5. Run the app: `streamlit run app.py`


## Run Instructions
- Open the Streamlit app in your browser.
- Navigate through the tabs: Home, Scheduler, AI Helper, Mood History.
- In Home tab: Capture face via camera input, record voice, get suggestions.
- In Scheduler: Add study schedules, start Pomodoro timer.
- In AI Helper: Ask questions about Math or Science.
- In Mood History: View charts of past moods.

## Notes
- Ensure camera and microphone permissions for face and voice detection.
- The app uses SQLite for data storage.
- For AI Q&A, if transformers is installed, it uses a QA model; otherwise, rule-based responses.
