from Domain.Service.IUserService import IUserService
from Domain.Service.JwtProvider import JwtProvider
from Domain.Model.JwtResponse import JwtResponse

TOKEN_TYPE = "Bearer"

class UserService(IUserService):
    def __init__(self, repository):
        self._repository = repository

    def reg_user(self, user):
        return self._repository.add_user(user)


    def auth_user(self, user):
        ans = self._repository.get_user(user)

        if not ans is None:
            jwt_access = JwtProvider.create_access(user)
            jwt_refresh = JwtProvider.create_refresh(user)
            return JwtResponse(TOKEN_TYPE, jwt_access, jwt_refresh)

        return ans

    def _user_from_refresh(self, refresh_token):
        user = JwtProvider.get_username(refresh_token)
        return user

    def refresh_access_token(self, refresh_token):
        user = self._user_from_refresh(refresh_token)
        if user is None:
            return None
        return JwtResponse(TOKEN_TYPE, JwtProvider.refresh_access(user), refresh_token)

    def refresh_refresh_token(self, refresh_token):
        user = self._user_from_refresh(refresh_token)
        if user is None:
            return None
        return JwtResponse(TOKEN_TYPE, JwtProvider.refresh_access(user), JwtProvider.refresh_refresh(user))