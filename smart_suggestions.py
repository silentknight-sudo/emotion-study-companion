def get_suggestion(face_emotion, voice_mood):
    """
    Return smart suggestions based on detected moods.
    """
    if face_emotion == "sleepy":
        return "You seem sleepy. Consider taking a break and hydrating."
    elif voice_mood == "nervous":
        return "Feeling nervous? Here's a motivational quote: 'Believe you can and you're halfway there.'"
    elif face_emotion == "happy":
        return "You're happy! Here's a study tip: Take short quizzes to reinforce learning."
    elif face_emotion == "neutral" and voice_mood == "calm":
        return "You seem calm and focused. Keep up the steady work!"
    else:
        return "Keep up the good work! Stay focused."
