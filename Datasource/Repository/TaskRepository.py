from Datasource.Repository.ITaskRepository import ITaskRepository
from Datasource.Mapper.TaskMapper import TaskMapper
from Datasource.Model.Task import Task
from sqlalchemy import select


class TaskRepository(ITaskRepository):
    def __init__(self, db):
        self._storage = db

    def save_task(self, task):
        model = TaskMapper.to_datasource(task)
        self._storage.session.add(model)
        self._storage.session.commit()
        return task

    def get_task(self, task_id):
        task = self._storage.session.get(Task, task_id)
        if task:
            return TaskMapper.to_domain(task)
        return None

    def get_all_tasks(self):
        tasks = self._storage.session.scalars(select(Task)).all()
        new_tasks = list()
        for i in tasks:
            new_tasks.append(TaskMapper.to_domain(i))
        return new_tasks

    def delete_task(self, task_id):
        task = self._storage.session.get(Task, task_id)
        if task:
            self._storage.session.delete(task)
            self._storage.session.commit()
            return task_id
        return None

    def change_title(self, task_id, data):
        task = self._storage.session.get(Task, task_id)
        if task:
            task.title = data['title']
            self._storage.session.commit()
            return task_id
        else: return None

    def change_descr(self, task_id, data):
        task = self._storage.session.get(Task, task_id)
        if task:
            task.descr = data['descr']
            self._storage.session.commit()
            return task_id
        else: return 404