try:
    import speech_recognition as sr
    import librosa
    import numpy as np
    voice_available = True
except ImportError as e:
    print(f"Voice analysis libraries not available: {e}")
    voice_available = False

def analyze_voice_mood(duration=3):
    """
    Record audio for 'duration' seconds, extract features with librosa, classify mood.
    Returns: mood string (angry, calm, nervous)
    """
    if not voice_available:
        return "calm"
    try:
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print("Recording voice...")
            audio = recognizer.listen(source, timeout=duration)
            print("Recording complete.")

        # Convert to numpy array
        audio_data = np.frombuffer(audio.get_raw_data(), dtype=np.int16)
        sample_rate = audio.sample_rate

        # Extract features with librosa
        mfccs = librosa.feature.mfcc(y=audio_data.astype(float), sr=sample_rate, n_mfcc=13)
        chroma = librosa.feature.chroma_stft(y=audio_data.astype(float), sr=sample_rate)
        spectral_centroid = librosa.feature.spectral_centroid(y=audio_data.astype(float), sr=sample_rate)

        # Simple classification based on features (placeholder logic)
        avg_centroid = np.mean(spectral_centroid)
        avg_mfcc = np.mean(mfccs)

        if avg_centroid > 3000:  # High pitch -> nervous
            mood = "nervous"
        elif avg_mfcc < -100:  # Low energy -> calm
            mood = "calm"
        else:
            mood = "angry"  # Default

        return mood
    except Exception as e:
        print(f"Error in voice analysis: {e}")
        return "calm"
