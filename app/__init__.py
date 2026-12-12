from flask import Flask

from app.extensions import csrf, db, login_manager, mail
from config import INSTANCE_DIR


def create_app():
    app = Flask(__name__)
    app.config.from_object("config.Config")
    INSTANCE_DIR.mkdir(parents=True, exist_ok=True)

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    mail.init_app(app)

    from app.models import User

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    from app.auth import auth_bp
    from app.main import main_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    from app.avatars import AVATARS, avatar_svg
    from app.lessons import RANKS, THEMES

    app.jinja_env.globals.update(avatar_svg=avatar_svg, AVATARS=AVATARS, THEMES=THEMES, RANKS=RANKS)

    @app.context_processor
    def inject_globals():
        return {"github_url": app.config.get("GITHUB_URL", "https://github.com")}

    with app.app_context():
        db.create_all()

    return app
