from abc import ABC, abstractclassmethod

class IUserService(ABC):
    @abstractclassmethod
    def reg_user(self, user):
        pass

    @abstractclassmethod
    def auth_user(self, user):
        pass