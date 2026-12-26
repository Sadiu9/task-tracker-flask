from Datasource.Storage.db import DATABASE_URI, db
from flask import Flask
from datetime import timedelta
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from DI import build_container
import os
from dotenv import load_dotenv

load_dotenv()
jwt = JWTManager()

def create_app():
    app = Flask(__name__)
    container = build_container()
    app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URI
    app.config["JWT_SECRET_KEY"] = os.getenv('JWT_SECRET_KEY')
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(minutes=10)
    app.config['JWT_REFRESH_TOKEN_EXPIRES'] = timedelta(weeks=2)

    jwt.init_app(app)

    migrate = Migrate()
    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(container.task_controller.task_bp)
    app.register_blueprint(container.task_controller.health_bp)
    app.register_blueprint(container.user_controller.user_bp)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)