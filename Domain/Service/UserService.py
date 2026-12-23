from werkzeug.security import generate_password_hash, check_password_hash

from Domain.Service.IUserService import IUserService

class UserService(IUserService):
    def __init__(self, repository):
        self._repository = repository

    def reg_user(self, User):


    def auth_user(self, User):
        pass