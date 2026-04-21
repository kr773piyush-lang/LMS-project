import os

from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_sqlalchemy import SQLAlchemy

from config.config import config_dict

db = SQLAlchemy()
jwt = JWTManager()


def seed_admin():
    from app.models import User

    admin_email = os.getenv("ADMIN_EMAIL", "admin@school.com").strip().lower()
    admin_username = os.getenv("ADMIN_USERNAME", "admin").strip()
    admin_password = os.getenv("ADMIN_PASSWORD", "admin123").strip()
    admin_first_name = os.getenv("ADMIN_FIRST_NAME", "System").strip()
    admin_last_name = os.getenv("ADMIN_LAST_NAME", "Admin").strip()

    existing_admin = User.query.filter_by(role=User.ROLE_ADMIN).first()
    if existing_admin:
        return

    admin = User(
        username=admin_username,
        email=admin_email,
        first_name=admin_first_name,
        last_name=admin_last_name,
        role=User.ROLE_ADMIN,
        status=User.STATUS_APPROVED,
        is_active=True,
    )
    admin.set_password(admin_password)
    db.session.add(admin)
    db.session.commit()


def create_app(config_name="development"):
    app = Flask(__name__)
    app.config.from_object(config_dict[config_name])

    db.init_app(app)
    jwt.init_app(app)
    CORS(app)

    from app.routes.auth_routes import auth_bp
    from app.routes.course_routes import course_bp
    from app.routes.dashboard_routes import dashboard_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(course_bp)
    app.register_blueprint(dashboard_bp)

    with app.app_context():
        db.create_all()
        seed_admin()

    return app
