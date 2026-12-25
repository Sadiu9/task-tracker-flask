from Datasource.Model.User import User as dsUser
from Domain.Model.User import User as domainUser
from werkzeug.security import generate_password_hash

class UserMapper:
    @staticmethod
    def to_datasource(user: domainUser):
        return dsUser(user.username, user.password)