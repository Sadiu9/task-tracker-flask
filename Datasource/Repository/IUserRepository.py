from abc import ABC, abstractclassmethod

class IUserRepository(ABC):
    @abstractclassmethod
    def get_user(self, user):
        pass

    @abstractclassmethod
    def add_user(self, user):
        pass