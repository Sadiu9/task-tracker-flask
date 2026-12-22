class TaskStorage:
    def __init__(self):
        self._db = dict()

    def save(self, task_id, task):
        self._db[task_id] = task

    def get(self, task_id: str):
        if not task_id in self._db:
            return None
        return self._db[task_id]

    def get_all(self):
        tasks = list()
        for i in self._db:
            tasks.append(self._db[i])
        return tasks

    def delete(self, task_id: str):
        if not task_id in self._db:
            return None
        return self._db.pop(task_id)