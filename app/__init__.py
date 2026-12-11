
import os
from flask import Flask, g


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)

    app.config["SECRET_KEY"] = os.environ.get(
        "SECRET_KEY", "student-task-manager-dev-key"
    )

    app.config["DATABASE"] = os.path.join(
        app.instance_path, "tasks.db"
    )

    # Apply test configuration before database initialization
    if test_config is not None:
        app.config.update(test_config)

    os.makedirs(app.instance_path, exist_ok=True)

    from app import models

    @app.teardown_appcontext
    def close_db(exception=None):
        db = g.pop("db", None)

        if db is not None:
            db.close()

    with app.app_context():
        models.init_db()

    from app.routes import main
    app.register_blueprint(main)

    return app
