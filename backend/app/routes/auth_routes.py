from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token, jwt_required
from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError

from app import db
from app.models import AdminNotification, Enrollment, User
from app.utils.auth import current_user, role_required
from app.utils.email import send_email

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


def _notify_admins_for_registration(user):
    admins = User.query.filter_by(role=User.ROLE_ADMIN).all()
    if not admins:
        return {"sent": False, "reason": "No admin users found"}

    notifications = [
        AdminNotification(
            admin_id=admin.id,
            title="New user registration",
            message=(
                f"{user.full_name()} registered with username {user.username} "
                f"and is waiting for approval."
            ),
        )
        for admin in admins
    ]
    db.session.add_all(notifications)

    result = send_email(
        subject="New user registration requires approval",
        body=(
            f"A new user has registered.\n\n"
            f"Name: {user.full_name()}\n"
            f"Username: {user.username}\n"
            f"Email: {user.email}\n"
            f"Status: {user.status}\n"
        ),
        recipients=[admin.email for admin in admins if admin.email],
    )
    return result


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json() or {}

    required_fields = ["username", "email", "password", "first_name", "last_name"]
    missing = [field for field in required_fields if not str(data.get(field, "")).strip()]
    if missing:
        return (
            jsonify(
                {
                    "success": False,
                    "message": f"Missing required fields: {', '.join(missing)}",
                }
            ),
            400,
        )

    if len(data["password"]) < 6:
        return (
            jsonify(
                {"success": False, "message": "Password must be at least 6 characters long"}
            ),
            400,
        )

    existing_user = User.query.filter(
        or_(User.username == data["username"], User.email == data["email"])
    ).first()
    if existing_user:
        return (
            jsonify(
                {
                    "success": False,
                    "message": "Username or email already exists",
                }
            ),
            409,
        )

    user = User(
        username=data["username"].strip(),
        email=data["email"].strip().lower(),
        first_name=data["first_name"].strip(),
        last_name=data["last_name"].strip(),
        mob_no=(data.get("mob_no") or "").strip() or None,
        course_interest=(data.get("course_interest") or "").strip() or None,
        role=User.ROLE_STUDENT,
        status=User.STATUS_PENDING,
    )
    user.set_password(data["password"])

    try:
        db.session.add(user)
        email_result = _notify_admins_for_registration(user)
        db.session.commit()
        return (
            jsonify(
                {
                    "success": True,
                    "message": (
                        "Registration successful. Your account is pending admin approval."
                    ),
                    "email_notification": email_result,
                    "user": user.to_dict(),
                }
            ),
            201,
        )
    except IntegrityError:
        db.session.rollback()
        return jsonify({"success": False, "message": "Could not register user"}), 500


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    username_or_email = (data.get("username") or data.get("email") or "").strip()
    password = data.get("password") or ""

    if not username_or_email or not password:
        return jsonify({"success": False, "message": "Username/email and password are required"}), 400

    user = User.query.filter(
        or_(User.username == username_or_email, User.email == username_or_email.lower())
    ).first()

    if not user or not user.verify_password(password):
        return jsonify({"success": False, "message": "Invalid username or password"}), 401

    if not user.is_active:
        return jsonify({"success": False, "message": "Your account is inactive"}), 403

    if user.status == User.STATUS_PENDING:
        return (
            jsonify(
                {
                    "success": False,
                    "message": "Your account is pending approval. Please wait for the admin.",
                }
            ),
            403,
        )

    if user.status == User.STATUS_REJECTED:
        return jsonify({"success": False, "message": "Your account has been rejected"}), 403

    access_token = create_access_token(identity=str(user.id))
    return (
        jsonify(
            {
                "success": True,
                "message": "Login successful",
                "access_token": access_token,
                "user": user.to_dict(),
            }
        ),
        200,
    )


@auth_bp.route("/profile", methods=["GET"])
@jwt_required()
def profile():
    user = current_user()
    if not user:
        return jsonify({"success": False, "message": "User not found"}), 404

    enrollments = Enrollment.query.filter_by(user_id=user.id, status="active").all()
    return (
        jsonify(
            {
                "success": True,
                "user": user.to_dict(),
                "purchased_courses": [enrollment.to_dict() for enrollment in enrollments],
            }
        ),
        200,
    )


@auth_bp.route("/logout", methods=["POST"])
@jwt_required()
def logout():
    return jsonify({"success": True, "message": "Logout successful"}), 200


@auth_bp.route("/users", methods=["GET"])
@role_required(User.ROLE_ADMIN, User.ROLE_HEAD_TEACHER, User.ROLE_TEACHER)
def list_users():
    viewer = current_user()
    users = User.query.order_by(User.created_at.desc()).all()
    return (
        jsonify(
            {
                "success": True,
                "users": [user.to_dict() for user in users],
                "viewer_role": viewer.role if viewer else None,
            }
        ),
        200,
    )


@auth_bp.route("/users", methods=["POST"])
@role_required(User.ROLE_ADMIN)
def create_user():
    data = request.get_json() or {}
    required_fields = ["username", "email", "password", "first_name", "last_name", "role"]
    missing = [field for field in required_fields if not str(data.get(field, "")).strip()]
    if missing:
        return jsonify({"success": False, "message": f"Missing fields: {', '.join(missing)}"}), 400

    role = data["role"]
    status = data.get("status", User.STATUS_APPROVED)
    if role not in User.ROLES:
        return jsonify({"success": False, "message": "Invalid role"}), 400
    if status not in User.STATUSES:
        return jsonify({"success": False, "message": "Invalid status"}), 400

    existing_user = User.query.filter(
        or_(User.username == data["username"], User.email == data["email"])
    ).first()
    if existing_user:
        return jsonify({"success": False, "message": "Username or email already exists"}), 409

    user = User(
        username=data["username"].strip(),
        email=data["email"].strip().lower(),
        first_name=data["first_name"].strip(),
        last_name=data["last_name"].strip(),
        mob_no=(data.get("mob_no") or "").strip() or None,
        course_interest=(data.get("course_interest") or "").strip() or None,
        role=role,
        status=status,
        is_active=bool(data.get("is_active", True)),
    )
    user.set_password(data["password"])
    db.session.add(user)
    db.session.commit()

    return jsonify({"success": True, "message": "User created", "user": user.to_dict()}), 201


@auth_bp.route("/users/<int:user_id>", methods=["PUT"])
@jwt_required()
def update_user(user_id):
    actor = current_user()
    user = User.query.get(user_id)
    data = request.get_json() or {}

    if not actor:
        return jsonify({"success": False, "message": "User not found"}), 404
    if not user:
        return jsonify({"success": False, "message": "Target user not found"}), 404

    is_self = actor.id == user.id
    if not is_self and not actor.is_admin():
        return jsonify({"success": False, "message": "Only admin can update other users"}), 403

    editable_fields = ["first_name", "last_name", "mob_no", "course_interest"]
    for field in editable_fields:
        if field in data:
            setattr(user, field, data[field] or None)

    if "email" in data and data["email"] != user.email:
        email_exists = User.query.filter(User.email == data["email"], User.id != user.id).first()
        if email_exists:
            return jsonify({"success": False, "message": "Email already in use"}), 409
        user.email = data["email"].strip().lower()

    if "password" in data and data["password"]:
        if len(data["password"]) < 6:
            return (
                jsonify({"success": False, "message": "Password must be at least 6 characters"}),
                400,
            )
        if not (is_self or actor.is_admin()):
            return jsonify({"success": False, "message": "Access denied"}), 403
        user.set_password(data["password"])

    if actor.is_admin():
        if "role" in data:
            if data["role"] not in User.ROLES:
                return jsonify({"success": False, "message": "Invalid role"}), 400
            user.role = data["role"]
        if "status" in data:
            if data["status"] not in User.STATUSES:
                return jsonify({"success": False, "message": "Invalid status"}), 400
            user.status = data["status"]
        if "is_active" in data:
            user.is_active = bool(data["is_active"])

    db.session.commit()
    return jsonify({"success": True, "message": "User updated", "user": user.to_dict()}), 200


@auth_bp.route("/notifications", methods=["GET"])
@role_required(User.ROLE_ADMIN)
def get_notifications():
    admin = current_user()
    notifications = (
        AdminNotification.query.filter_by(admin_id=admin.id)
        .order_by(AdminNotification.created_at.desc())
        .all()
    )
    return (
        jsonify(
            {
                "success": True,
                "notifications": [notification.to_dict() for notification in notifications],
            }
        ),
        200,
    )
