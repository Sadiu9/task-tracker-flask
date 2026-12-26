from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity

from Web.Model.User import User
from Web.Mapper.UserMapper import UserMapper

class UserController:
    def __init__(self, service):
        self._service = service

        self.user_bp = Blueprint('user', __name__)

        self.user_bp.add_url_rule('/api/v1/auth/register', view_func = self.register, methods = ['POST'])
        self.user_bp.add_url_rule('/api/v1/auth/login', view_func = self.login, methods = ['POST'])
        self.user_bp.add_url_rule('/api/v1/me', view_func = self.get_user, methods = ['GET'])
        self.user_bp.add_url_rule('/api/v1/refresh/access/<string:refresh_token>', view_func = self.refresh_access_token, methods = ['GET'])
        self.user_bp.add_url_rule('/api/v1/refresh/refresh/<string:refresh_token>', view_func = self.refresh_refresh_token, methods = ['GET'])


    def register(self):
        data = request.get_json(silent=True)
        if not isinstance(data, dict) or not data.get('username') or not data.get('password'):
            return jsonify({'error': 'invalid_data'}), 400

        model = User(data['username'], data['password'])
        ans = self._service.reg_user(UserMapper.to_domain(model))
        if ans is None:
            return {'error':'The username is taken.'}, 409
        return jsonify({'username': model.username}), 200


    def login(self):
        data = request.get_json(silent=True)
        if not isinstance(data, dict) or not data.get('username') or not data.get('password'):
            return jsonify({'error': 'invalid_data'}), 400

        model = User(data['username'], data['password'])
        ans = self._service.auth_user(UserMapper.to_domain(model))
        if ans is None:
            return jsonify({'error': 'Invalid username or password'}), 401

        return jsonify({
            'access_token': ans.access_token,
            'refresh_token': ans.refresh_token
        }), 200

    @jwt_required()
    def get_user(self):
        current_user = get_jwt_identity()
        return jsonify({'status': 200,
                        'user': current_user})

    def refresh_access_token(self, refresh_token: str):
        new_token = self._service.refresh_access_token(refresh_token)
        if new_token is None:
            return jsonify({'error': 'Invalid or expired refresh token'}), 401
        return jsonify({
            "access_token":new_token.access_token
        })

    def refresh_refresh_token(self, refresh_token: str):
        new_token = self._service.refresh_refresh_token(refresh_token)
        if new_token is None:
            return jsonify({'error': 'Invalid or expired refresh token'}), 401
        return jsonify({
            'access_token': new_token.access_token,
            'refresh_token': new_token.refresh_token
        })