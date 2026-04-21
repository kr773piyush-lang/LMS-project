from flask import Blueprint, jsonify

from app.models import AdminNotification, Course, Enrollment, User
from app.utils.auth import current_user, role_required

dashboard_bp = Blueprint("dashboard", __name__, url_prefix="/api/dashboard")


@dashboard_bp.route("/summary", methods=["GET"])
@role_required(User.ROLE_ADMIN, User.ROLE_HEAD_TEACHER, User.ROLE_TEACHER, User.ROLE_STUDENT)
def dashboard_summary():
    user = current_user()

    if user.role == User.ROLE_ADMIN:
        return (
            jsonify(
                {
                    "success": True,
                    "summary": {
                        "total_users": User.query.count(),
                        "pending_users": User.query.filter_by(status=User.STATUS_PENDING).count(),
                        "approved_students": User.query.filter_by(
                            role=User.ROLE_STUDENT, status=User.STATUS_APPROVED
                        ).count(),
                        "total_courses": Course.query.count(),
                        "total_enrollments": Enrollment.query.count(),
                        "notifications": len(
                            AdminNotification.query.filter_by(admin_id=user.id, is_read=False).all()
                        ),
                    },
                }
            ),
            200,
        )

    if user.role in [User.ROLE_HEAD_TEACHER, User.ROLE_TEACHER]:
        managed_courses = (
            Course.query.filter_by(created_by_id=user.id).count()
            if user.role == User.ROLE_TEACHER
            else Course.query.count()
        )
        return (
            jsonify(
                {
                    "success": True,
                    "summary": {
                        "total_users": User.query.count(),
                        "students": User.query.filter_by(role=User.ROLE_STUDENT).count(),
                        "courses_visible": Course.query.count(),
                        "courses_managed": managed_courses,
                    },
                }
            ),
            200,
        )

    purchased = Enrollment.query.filter_by(user_id=user.id, status="active").count()
    return (
        jsonify(
            {
                "success": True,
                "summary": {
                    "purchased_courses": purchased,
                    "available_courses": Course.query.count(),
                    "pending_status": user.status == User.STATUS_PENDING,
                },
            }
        ),
        200,
    )
