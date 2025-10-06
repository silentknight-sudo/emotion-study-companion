import sqlite3

def init_db():
    conn = sqlite3.connect('emotion_study_companion.db')
    cursor = conn.cursor()

    # Create mood_history table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS mood_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            face_emotion TEXT,
            voice_mood TEXT
        )
    ''')

    # Create study_schedules table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS study_schedules (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            date TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    print("Database initialized successfully.")
