from abc import ABC, abstractclassmethod

class ITaskService(ABC):
    @abstractclassmethod
    def create_task(self, task):
        pass

    @abstractclassmethod
    def get_task(self, task_id):
        pass

    @abstractclassmethod
    def get_all_tasks(self):
        pass

    @abstractclassmethod
    def delete_task(self, task_id):
        pass

    @abstractclassmethod
    def patch_task(self, task_id, data):
        pass