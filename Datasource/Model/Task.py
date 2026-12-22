from Datasource.Storage.db import db
from sqlalchemy import func


class Task(db.Model):
    __tablename__ = 'tasks'

    task_id = db.Column(db.Text, primary_key = True, nullable = False)
    title = db.Column(db.Text, nullable = False)
    descr = db.Column(db.Text)