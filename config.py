import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-change-in-prod'
    LOG_DIR = 'logs'
    RESUME_PATH = 'static/resume.pdf'
