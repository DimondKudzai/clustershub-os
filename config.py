import os

class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///clusters.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.getenv("SECRET_KEY", "1234")
