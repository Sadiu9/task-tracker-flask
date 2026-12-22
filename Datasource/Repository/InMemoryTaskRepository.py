from Datasource.Mapper.TaskMapper import TaskMapper
from Datasource.Repository.ITaskRepository import ITaskRepository

class InMemoryTaskRepository(ITaskRepository):
    def __init__(self, storage):
        self._storage = storage

    def save_task(self, task):
        t = TaskMapper.to_datasource(task)

        task_id = t.task_id
        self._storage.save(task_id, t)

    def get_task(self, task_id):
        task = self._storage.get(task_id)
        if task is None:
            return None
        return TaskMapper.to_domain(task)

    def get_all_tasks(self):
        task_list = self._storage.get_all()
        list_to_domain = list()
        for i in task_list:
            list_to_domain.append(TaskMapper.to_domain(i))
        return list_to_domain

    def delete_task(self, task_id):
        status = self._storage.delete(task_id)
        if status is None:
            return None
        return status.task_id
