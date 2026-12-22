from Datasource.Storage.db import DATABASE_URI, db
from flask import Flask
from flask_migrate import Migrate
from DI import build_container

def create_app():
    app = Flask(__name__)
    container = build_container()
    app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URI
    migrate = Migrate()
    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(container.controller.task_bp)
    app.register_blueprint(container.controller.health_bp)
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)