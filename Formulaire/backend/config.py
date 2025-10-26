import os

class Config:
    """Configuration de base"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-change-in-production'
    DATABASE = os.environ.get('DATABASE_PATH') or 'farha_members.db'
    DEBUG = False
    
class DevelopmentConfig(Config):
    """Configuration développement"""
    DEBUG = True
    
class ProductionConfig(Config):
    """Configuration production"""
    DEBUG = False
    
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}