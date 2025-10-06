import sqlite3
import streamlit as st
from datetime import datetime, timedelta
import time

DB_NAME = 'emotion_study_companion.db'

def add_schedule(subject, start_time, end_time, date):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO study_schedules (subject, start_time, end_time, date)
        VALUES (?, ?, ?, ?)
    ''', (subject, start_time, end_time, date))
    conn.commit()
    conn.close()

def get_schedules():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM study_schedules ORDER BY date, start_time')
    schedules = cursor.fetchall()
    conn.close()
    return schedules

import streamlit as st
import time

def pomodoro_timer(study_minutes=25, break_minutes=5):
    st.write(f"Pomodoro started: {study_minutes} minutes study, {break_minutes} minutes break.")
    timer_placeholder = st.empty()
    for i in range(study_minutes * 60, 0, -1):
        mins, secs = divmod(i, 60)
        timer_placeholder.text(f"Study Time Remaining: {mins:02d}:{secs:02d}")
        time.sleep(1)
    timer_placeholder.text("Time for a break!")
    for i in range(break_minutes * 60, 0, -1):
        mins, secs = divmod(i, 60)
        timer_placeholder.text(f"Break Time Remaining: {mins:02d}:{secs:02d}")
        time.sleep(1)
    timer_placeholder.text("Break over! Ready for next session.")
