from werkzeug.security import generate_password_hash, check_password_hash

class UserStorage:
    def __init__(self):
        self._storage = dict()

    def add_user(self, user):
        if user.username in self._storage:
            return None
        self._storage[user.username] = generate_password_hash(user.password)
        return user.username

    def get_user(self, user):
        if not user.username in self._storage:
            return None

        if not check_password_hash(self._storage[user.username], user.password):
            return None

        return user.username