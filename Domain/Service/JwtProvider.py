from flask_jwt_extended import create_refresh_token, create_access_token, decode_token

class JwtProvider:
    @staticmethod
    def create_access(user):
        return create_access_token(identity=user.username)

    @staticmethod
    def create_refresh(user):
        return create_refresh_token(identity=user.username)

    @staticmethod
    def refresh_access(username):
        return create_access_token(identity=username)

    @staticmethod
    def refresh_refresh(username):
        return create_refresh_token(identity=username)
    @staticmethod
    def validate_access_token(access_token):
        return JwtProvider.decode(access_token, 'access')

    @staticmethod
    def validate_refresh_token(refresh_token):
        return JwtProvider.decode(refresh_token, 'refresh')

    @staticmethod
    def get_username(token):
        payload = JwtProvider.decode(token, 'refresh')
        return payload['sub'] if payload else None

    @staticmethod
    def decode(token: str, token_type: str | None):
        try:
            payload = decode_token(token)
        except Exception:
            return None

        if token_type is not None and payload.get('type') != token_type:
            return None
        return payload