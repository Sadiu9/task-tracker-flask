from Datasource.Repository.IUserRepository import IUserRepository
from Datasource.Mapper.UserMapper import UserMapper
from Datasource.Model.User import User
from sqlalchemy import select
from werkzeug.security import generate_password_hash, check_password_hash

class UserRepository(IUserRepository):
    def __init__(self, db):
        self._storage = db

    def get_user(self, user):
        user = UserMapper.to_datasource(user)
        db_user = self._storage.session.scalars(select(User).where(User.username == user.username)).first()
        if db_user and check_password_hash(db_user.password, user.password):
            return user.username
        return None


    def add_user(self, user):
        user = UserMapper.to_datasource(user)
        db_user = self._storage.session.scalars(select(User).where(User.username == user.username)).first()
        if db_user:
            return None
        user = User(username = user.username, password = generate_password_hash(user.password))
        self._storage.session.add(user)
        self._storage.session.commit()
        return user.username