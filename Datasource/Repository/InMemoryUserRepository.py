from Datasource.Repository.IUserRepository import IUserRepository
from Datasource.Mapper.UserMapper import UserMapper
class InMemoryUserRepository(IUserRepository):
    def __init__(self, storage):
        self._storage = storage

    def get_user(self, user):
        return self._storage.get_user(user)

    def add_user(self, user):
        return self._storage.add_user(UserMapper.to_datasource(user))

