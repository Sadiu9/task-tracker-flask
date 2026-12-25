from flask_jwt_extended import create_refresh_token, create_access_token, decode_token

class JwtProvider:
    @staticmethod
    def create_access(user):
        return create_access_token(identity=user.username)

    @staticmethod
    def create_refresh(user):
        return create_refresh_token(identity=user.username)