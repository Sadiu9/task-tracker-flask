import os
from dotenv import load_dotenv
from flask_sqlalchemy import SQLAlchemy

load_dotenv()

DATABASE_URI = os.getenv("DATABASE_URL")

db = SQLAlchemy()