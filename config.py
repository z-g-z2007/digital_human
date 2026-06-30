class Config:
    SECRET_KEY = 'your-secret-key'
    UPLOAD_FOLDER = 'static/uploads'
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
    KB_PATH = 'knowledge_base/data'
    TTS_MODEL_PATH = 'models/tts'
    EMOTION_MODEL_PATH = 'models/emotion'