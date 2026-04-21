from functools import wraps

from flask import jsonify
from flask_jwt_extended import get_jwt_identity, jwt_required

from app.models import User


def current_user():
    user_id = get_jwt_identity()
    try:
        user_id = int(user_id)
    except (TypeError, ValueError):
        return None
    return User.query.get(user_id)


def role_required(*roles):
    def decorator(fn):
        @wraps(fn)
        @jwt_required()
        def wrapper(*args, **kwargs):
            user = current_user()
            if not user:
                return jsonify({"success": False, "message": "User not found"}), 404
            if roles and user.role not in roles:
                return (
                    jsonify({"success": False, "message": "Access denied for this role"}),
                    403,
                )
            return fn(*args, **kwargs)

        return wrapper

    return decorator
