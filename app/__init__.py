from flask import Flask
from .extensions import db, login_manager, jwt


def create_app():
    app = Flask(__name__)
    app.config.from_object("config.Config")

    db.init_app(app)
    login_manager.init_app(app)
    jwt.init_app(app)

    login_manager.login_view = "main.login"

    from .routes import main
    app.register_blueprint(main)

    from .api.routes import api
    app.register_blueprint(api, url_prefix="/api")

    with app.app_context():
        db.create_all()

    return app


# 👇 USER LOADER OUTSIDE create_app BUT AFTER imports
from .models import User

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))
