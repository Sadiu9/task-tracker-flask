from Domain.Service.ITaskSerivce import ITaskService
from Domain.Model.Task import Task

class TaskService(ITaskService):
    def __init__(self, repository):
        self._repository = repository

    def create_task(self, task: Task):
        self._repository.save_task(task)
        return task.task_id

    def get_task(self, task_id: str, current_user: str):
        return self._repository.get_task(task_id, current_user)

    def get_all_tasks(self, current_user):
        task_list = self._repository.get_all_tasks(current_user)
        return task_list

    def delete_task(self, task_id: str, current_user):
        return self._repository.delete_task(task_id, current_user)

    def patch_task(self, task_id, data, current_user):
        status = ''
        if data.get('title'):
            status = self._repository.change_title(task_id, data, current_user)
        if data.get('descr'):
            status = self._repository.change_descr(task_id, data, current_user)
        return status