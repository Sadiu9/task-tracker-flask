class JwtResponse:
    def __init__(self, token_type, access_token, refresh_token):
        self.token_type = token_type
        self.access_token = access_token
        self.refresh_token = refresh_token