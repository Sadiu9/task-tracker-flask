from flask import Blueprint, jsonify, request
from Web.Model.Task import Task
from Web.Mapper.TaskMapper import TaskMapper

class Controller:
    def __init__(self, t_service):
        self._service = t_service
        self.task_bp = Blueprint('task', __name__)
        
        self.health_bp = Blueprint('health', __name__)

        self.task_bp.add_url_rule('/api/v1/tasks', view_func = self.get_all_tasks, methods = ['GET'])
        self.task_bp.add_url_rule('/api/v1/tasks', view_func = self.create_task, methods = ['POST'])
        self.task_bp.add_url_rule('/api/v1/tasks/<string:task_id>', view_func = self.get_task, methods = ['GET'])
        self.task_bp.add_url_rule('/api/v1/tasks/<string:task_id>', view_func = self.patch_task, methods = ['PATCH'])
        self.task_bp.add_url_rule('/api/v1/tasks/<string:task_id>', view_func = self.delete_task, methods = ['DELETE'])

        self.health_bp.add_url_rule('/health', view_func = self.health, methods = ['GET'])

    def health(self):
        return jsonify({
            "status": "ok",
            "service": "task-tracker"
        })

    def get_all_tasks(self):
        task_list = self._service.get_all_tasks()
        new_task_list = list()
        for i in task_list:
            new_task_list.append(TaskMapper.to_web(i))
        return jsonify(new_task_list)

    def create_task(self):
        data = request.get_json(silent=True)
        if not isinstance(data, dict) or not data.get('title') or data['title'].strip() == '':
            return jsonify({"error": "Title field is required"}), 400
        if not data.get('descr') or data['descr'].strip() == '':
            task = Task(None, data['title'], None)
        else: task = Task(None, data['title'], data['descr'])

        domain_task = TaskMapper.to_domain(task)
        return jsonify({"id":self._service.create_task(domain_task)}), 201

    def get_task(self, task_id: str):
        task = self._service.get_task(task_id)
        if task is None:
            return jsonify({"error": "id not found"}), 404
        return jsonify(TaskMapper.to_web(task))

    def delete_task(self, task_id: str):
        status = self._service.delete_task(task_id)
        if status is None:
            return jsonify({'error': 'task_id not found'}), 404
        return jsonify({'id': task_id})

    def patch_task(self, task_id: str):
        data = request.get_json()
        if not isinstance(data, dict) or not data.get('title') and not data.get('descr'):
            return jsonify({"error": "Field is required"}), 400
        if data.get('title') and data['title'].strip() == '' or data.get('descr') and data['descr'].strip() == '':
            return jsonify({'error': 'request is empty'}), 400

        response = self._service.patch_task(task_id, data)
        if response is None:
            return jsonify({'error': 'Internal Server Error'}), 500
        if response == 404:
            return jsonify({'error': 'task_id not found'}), 404
        return jsonify({'id':response})