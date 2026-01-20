import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'ein-geheimes-schluessel-wort'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///zeiterfassung.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
