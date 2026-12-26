from Datasource.Storage.db import db

class User(db.Model):
    __tablename__ = 'users'

    username = db.Column(db.Text, primary_key = True, nullable = False)
    password = db.Column(db.Text, nullable = False)