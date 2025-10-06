import sqlite3
import streamlit as st
import matplotlib.pyplot as plt
from datetime import datetime

DB_NAME = 'emotion_study_companion.db'

def log_mood(face_emotion, voice_mood):
    timestamp = datetime.now().isoformat()
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO mood_history (timestamp, face_emotion, voice_mood)
        VALUES (?, ?, ?)
    ''', (timestamp, face_emotion, voice_mood))
    conn.commit()
    conn.close()

def get_mood_history():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT timestamp, face_emotion, voice_mood FROM mood_history ORDER BY timestamp')
    data = cursor.fetchall()
    conn.close()
    return data

def show_charts():
    data = get_mood_history()
    if not data:
        st.write("No mood history available.")
        return

    timestamps = [row[0] for row in data]
    face_emotions = [row[1] for row in data]
    voice_moods = [row[2] for row in data]

    # Simple bar chart for emotions
    fig, ax = plt.subplots()
    emotions = ['happy', 'sad', 'angry', 'neutral', 'sleepy', 'nervous', 'calm']
    face_counts = {e: face_emotions.count(e) for e in emotions}
    voice_counts = {e: voice_moods.count(e) for e in emotions}

    ax.bar(emotions, [face_counts[e] for e in emotions], label='Face Emotions')
    ax.bar(emotions, [voice_counts[e] for e in emotions], bottom=[face_counts[e] for e in emotions], label='Voice Moods')
    ax.set_ylabel('Count')
    ax.set_title('Mood Trends')
    ax.legend()
    st.pyplot(fig)
