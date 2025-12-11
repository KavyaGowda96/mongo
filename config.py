"""
MongoDB Configuration File
Configure your database connection settings here
"""

import os

class Config:
    """Base configuration"""
    
    # MongoDB Settings
    MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
    DATABASE_NAME = os.getenv('DATABASE_NAME', 'clientDB')
    COLLECTION_NAME = os.getenv('COLLECTION_NAME', 'clients')
    
    # Server connection timeout (milliseconds)
    SERVER_SELECTION_TIMEOUT = 5000
    
    # Flask Settings
    DEBUG = True
    PORT = 5000
    HOST = '127.0.0.1'
    
    # Security (for production)
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    # In production, always use environment variables
    MONGO_URI = os.getenv('MONGO_URI')
    SECRET_KEY = os.getenv('SECRET_KEY')


# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
