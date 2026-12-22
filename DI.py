from dataclasses import dataclass

from Datasource.Repository.InMemoryTaskRepository import InMemoryTaskRepository
from Datasource.Repository.TaskRepository import TaskRepository
from Domain.Service.TaskService import TaskService
from Web.Routes.Controller import Controller
from Datasource.Storage.InMemoryTaskStorage import TaskStorage
from Datasource.Storage.db import db

@dataclass
class Container:
    repo: TaskRepository
    t_service: TaskService
    controller: Controller

def build_container():
    storage = db
    #storage = TaskStorage()
    repo = TaskRepository(storage)
    t_service = TaskService(repo)
    controller = Controller(t_service)
    return Container(
        repo=repo,
        t_service=t_service,
        controller=controller
    )
