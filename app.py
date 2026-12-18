import os
from flask import Flask
from flask_login import LoginManager, current_user, login_user
from config import Config
from models import User, db
from seed import seed_database


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Ensure instance directory exists for SQLite
    os.makedirs(os.path.join(app.root_path, "instance"), exist_ok=True)

    db.init_app(app)

    login_manager = LoginManager()
    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "info"
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Register blueprints
    from routes.auth import auth_bp
    from routes.dashboard import dashboard_bp
    from routes.learning import learning_bp
    from routes.tutor import tutor_bp
    from routes.personalized import personalized_bp
    from routes.quizzes import quizzes_bp
    from routes.planner import planner_bp
    from routes.progress import progress_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(learning_bp)
    app.register_blueprint(tutor_bp)
    app.register_blueprint(personalized_bp)
    app.register_blueprint(quizzes_bp)
    app.register_blueprint(planner_bp)
    app.register_blueprint(progress_bp)

    with app.app_context():
        db.create_all()
        seed_database()

        if not User.query.first():
            default_user = User(name="Student", email="student@eduai.local")
            default_user.set_password("eduai-default")
            db.session.add(default_user)
            db.session.commit()

    @app.before_request
    def auto_login_default_student():
        if not current_user.is_authenticated:
            user = User.query.first()
            if user:
                login_user(user)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
