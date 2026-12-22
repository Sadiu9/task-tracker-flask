from Domain.Service.ITaskSerivce import ITaskService
from Domain.Model.Task import Task

class TaskService(ITaskService):
    def __init__(self, repository):
        self._repository = repository

    def create_task(self, task: Task):
        self._repository.save_task(task)
        return task.task_id

    def get_task(self, task_id: str):
        return self._repository.get_task(task_id)

    def get_all_tasks(self):
        task_list = self._repository.get_all_tasks()
        return task_list

    def delete_task(self, task_id: str):
        return self._repository.delete_task(task_id)

    def patch_task(self, task_id, data):
        status = ''
        if data.get('title'):
            status = self._repository.change_title(task_id, data)
        if data.get('descr'):
            status = self._repository.change_descr(task_id, data)
        return status