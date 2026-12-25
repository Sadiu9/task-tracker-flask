from uuid import uuid4
from datetime import datetime

class Task:
    def __init__(self, task_id:str | None, title:str, descr:str | None, owner):
        self.task_id = task_id if task_id is not None else str(uuid4())
        self.title = title
        self.descr = descr
        self.owner = owner