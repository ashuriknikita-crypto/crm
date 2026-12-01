from flask import Flask

from backend.api import api_bp
from backend.config import config
from backend.extensions import db


def create_app(config_name="default"):
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static",
    )
    app.config.from_object(config[config_name])

    db.init_app(app)

    app.register_blueprint(api_bp)

    @app.route("/")
    def index():
        from flask import render_template

        return render_template("index.html")

    return app