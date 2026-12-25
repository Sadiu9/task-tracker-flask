from Web.Model.Task import Task as w_task
from Domain.Model.Task import Task as d_task

class TaskMapper:
    @staticmethod
    def to_domain(t: w_task):
        t_id = t.task_id if t.task_id is not None else None
        task = d_task(t_id, t.title, t.descr, t.owner)
        return task

    @staticmethod
    def to_web(t: d_task):
        task = w_task(t.task_id, t.title, t.descr, t.owner)
        return task