from Domain.Model.User import User as domainUser
from Web.Model.User import User as webUser

class UserMapper:
    @staticmethod
    def to_domain(user: webUser):
        return domainUser(user.username, user.password)