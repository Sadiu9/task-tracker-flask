from Datasource.Model.User import User as dsUser
from Domain.Model.User import User as domainUser

class UserMapper:
    @staticmethod
    def to_datasource(user: domainUser):
        return dsUser(username = user.username, password = user.password)