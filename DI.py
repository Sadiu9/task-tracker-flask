from dataclasses import dataclass

from Datasource.Repository.InMemoryTaskRepository import InMemoryTaskRepository
from Datasource.Repository.TaskRepository import TaskRepository
from Domain.Service.TaskService import TaskService
from Web.Routes.Controller import Controller
from Datasource.Storage.InMemoryTaskStorage import TaskStorage
from Datasource.Storage.db import db

# from Datasource.Storage.InMemoryUserStorage import UserStorage
from Datasource.Repository.UserRepository import UserRepository
# from Datasource.Repository.InMemoryUserRepository import InMemoryUserRepository
from Domain.Service.UserService import UserService
from Web.Routes.UserController import UserController

@dataclass
class Container:
    task_repository: TaskRepository
    task_service: TaskService
    task_controller: Controller

    user_repo: InMemoryUserRepository
    user_service: UserService
    user_controller: UserController

def build_container():
    task_storage = db
    #user_storage = UserStorage()
    #storage = TaskStorage()

    task_repo = TaskRepository(task_storage)
    # user_repo = InMemoryUserRepository(user_storage)
    user_repo = UserRepository(task_storage)

    user_service = UserService(user_repo)
    task_service = TaskService(task_repo)

    task_controller = Controller(task_service)
    user_controller = UserController(user_service)

    return Container(
        task_repository = task_repo,
        task_service = task_service,
        task_controller = task_controller,
        user_repo = user_repo,
        user_service = user_service,
        user_controller = user_controller
    )
