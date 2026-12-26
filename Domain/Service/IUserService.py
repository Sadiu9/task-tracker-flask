from abc import ABC, abstractclassmethod

class IUserService(ABC):
    @abstractclassmethod
    def reg_user(self, user):
        pass

    @abstractclassmethod
    def auth_user(self, user):
        pass

    @abstractclassmethod
    def _user_from_refresh(self, refresh_token):
        pass

    @abstractclassmethod
    def refresh_access_token(self, refresh_token):
        pass

    @abstractclassmethod
    def refresh_refresh_token(self, refresh_token):
        pass