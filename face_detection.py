try:
    import cv2
    from deepface import DeepFace
    import numpy as np
    deepface_available = True
except ImportError as e:
    print(f"DeepFace not available: {e}")
    deepface_available = False

def detect_face_emotion(image):
    """
    Detect emotion from face image using DeepFace.
    image: PIL Image or numpy array
    Returns: emotion string (happy, sad, angry, etc.)
    """
    if not deepface_available:
        return "neutral"
    try:
        # Convert PIL to numpy if needed
        if hasattr(image, 'convert'):
            image = np.array(image)
        # Analyze emotion
        result = DeepFace.analyze(image, actions=['emotion'], enforce_detection=False)
        if result:
            emotion = result[0]['dominant_emotion']
            return emotion
        else:
            return "neutral"
    except Exception as e:
        print(f"Error in face detection: {e}")
        return "neutral"
