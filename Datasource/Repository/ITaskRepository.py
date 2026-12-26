from abc import ABC, abstractclassmethod

class ITaskRepository(ABC):
    @abstractclassmethod
    def save_task(self, task):
        pass

    @abstractclassmethod
    def get_task(self, task_id, owner):
        pass

    @abstractclassmethod
    def get_all_tasks(self, owner):
        pass

    @abstractclassmethod
    def delete_task(self, task_id, owner):
        pass

    @abstractclassmethod
    def change_title(self, task_id, data, owner):
        pass

    @abstractclassmethod
    def change_descr(self, task_id, data, owner):
        pass