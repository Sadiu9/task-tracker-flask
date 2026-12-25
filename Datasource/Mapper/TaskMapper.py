from Datasource.Model.Task import Task as DsTask
from Domain.Model.Task import Task as DomainTask

class TaskMapper:
    @staticmethod
    def to_datasource(task: DomainTask):
        model = DsTask(task_id = task.task_id, title = task.title, descr = task.descr, owner = task.owner)
        return model

    @staticmethod
    def to_domain(task: DsTask):
        model = DomainTask(task.task_id, task.title, task.descr, task.owner)
        return model