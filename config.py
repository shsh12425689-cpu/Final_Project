import os
from datetime import timedelta

class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key-here-change-in-production'
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    
    # Model paths
    MODELS_DIR = os.path.join(BASE_DIR, 'saved_models')
    BEST_MODEL_PATH = os.path.join(MODELS_DIR, 'best_model.pkl')
    LABEL_ENCODER_PATH = os.path.join(MODELS_DIR, 'label_encoder.pkl')
    TFIDF_SKILLS_PATH = os.path.join(MODELS_DIR, 'tfidf_skills_vectorizer.pkl')
    TFIDF_DESC_PATH = os.path.join(MODELS_DIR, 'tfidf_desc_vectorizer.pkl')
    TFIDF_ALL_PATH = os.path.join(MODELS_DIR, 'tfidf_all_vectorizer.pkl')
    SCALER_PATH = os.path.join(MODELS_DIR, 'standard_scaler.pkl')
    METADATA_PATH = os.path.join(MODELS_DIR, 'model_metadata.json')
    
    # Session configuration
    PERMANENT_SESSION_LIFETIME = timedelta(hours=2)
    
    # Upload configuration
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # API configuration
    JSON_SORT_KEYS = False
    JSONIFY_PRETTYPRINT_REGULAR = True

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False

class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
