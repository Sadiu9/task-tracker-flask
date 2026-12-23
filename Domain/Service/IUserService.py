from abc import ABC, abstractclassmethod

class IUserService(ABC):
    @abstractclassmethod
    def reg_user(self, User):
        pass

    @abstractclassmethod
    def auth_user(self, User):
        pass