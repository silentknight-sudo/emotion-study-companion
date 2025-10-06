import streamlit as st
import sqlite3
from datetime import datetime
import init_db  # Import to initialize DB if needed

# Initialize DB on app start
init_db.init_db()

# Import modules
from face_detection import detect_face_emotion
from voice_analysis import analyze_voice_mood
from smart_suggestions import get_suggestion
from scheduler import pomodoro_timer, add_schedule, get_schedules
from ai_helper import get_answer
from mood_history import log_mood, show_charts

st.title("Emotion-Based Study Companion")

# Tabs
tab1, tab2, tab3, tab4 = st.tabs(["Home", "Scheduler", "AI Helper", "Mood History"])

with tab1:
    st.header("Home - Live Mood Detection & Suggestions")
    face_emotion = None
    voice_mood = None

    # Camera input for face
    img_file = st.camera_input("Take a photo for face emotion detection")
    if img_file is not None:
        face_emotion = detect_face_emotion(img_file)
        st.write(f"Face emotion detected: {face_emotion}")

    # Button for voice recording
    if st.button("Record Voice (3 seconds)"):
        voice_mood = analyze_voice_mood(3)
        st.write(f"Voice mood analyzed: {voice_mood}")

    # If both detected, log and show suggestion
    if face_emotion and voice_mood:
        log_mood(face_emotion, voice_mood)
        suggestion = get_suggestion(face_emotion, voice_mood)
        st.subheader("Smart Suggestions")
        st.write(suggestion)
    elif face_emotion or voice_mood:
        st.write("Detect both face and voice for full suggestions.")

with tab2:
    st.header("Scheduler - Timetable & Pomodoro")
    # Manage schedules
    st.subheader("Study Schedules")
    # Form to add schedule
    with st.form("schedule_form"):
        subject = st.text_input("Subject")
        start_time = st.time_input("Start Time")
        end_time = st.time_input("End Time")
        date = st.date_input("Date")
        submitted = st.form_submit_button("Add Schedule")
        if submitted:
            add_schedule(subject, start_time.strftime("%H:%M"), end_time.strftime("%H:%M"), date.strftime("%Y-%m-%d"))
            st.success("Schedule added!")

    # Display existing schedules
    schedules = get_schedules()
    if schedules:
        st.write("Existing Schedules:")
        for s in schedules:
            st.write(f"{s[1]} on {s[4]} from {s[2]} to {s[3]}")

    # Pomodoro Timer
    st.subheader("Pomodoro Timer")
    if st.button("Start Pomodoro (25 min)"):
        pomodoro_timer()

with tab3:
    st.header("AI Helper - Q&A for Study Notes")
    query = st.text_input("Ask a question about Math or Science")
    if st.button("Get Answer"):
        answer = get_answer(query)
        st.write(f"Answer: {answer}")

with tab4:
    st.header("Mood History - Charts")
    show_charts()
