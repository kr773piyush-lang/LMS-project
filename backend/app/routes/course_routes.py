from flask import Blueprint, jsonify, request

from app import db
from app.models import Course, CourseMaterial, Enrollment, User
from app.utils.auth import current_user, role_required

course_bp = Blueprint("courses", __name__, url_prefix="/api/courses")


def _course_or_404(course_id):
    course = Course.query.get(course_id)
    if not course:
        return None, (jsonify({"success": False, "message": "Course not found"}), 404)
    return course, None


def _can_edit_course(user, course):
    if not user:
        return False
    if user.is_admin() or user.role == User.ROLE_HEAD_TEACHER:
        return True
    return user.role == User.ROLE_TEACHER and course.created_by_id == user.id


@course_bp.route("/public", methods=["GET"])
def public_courses():
    courses = Course.query.order_by(Course.created_at.desc()).all()
    return jsonify({"success": True, "courses": [course.to_dict() for course in courses]}), 200


@course_bp.route("", methods=["GET"])
@role_required(User.ROLE_ADMIN, User.ROLE_HEAD_TEACHER, User.ROLE_TEACHER, User.ROLE_STUDENT)
def list_courses():
    user = current_user()

    if user.role == User.ROLE_STUDENT:
        enrollments = Enrollment.query.filter_by(user_id=user.id, status="active").all()
        courses = [enrollment.course for enrollment in enrollments]
        return (
            jsonify(
                {
                    "success": True,
                    "courses": [
                        course.to_dict(include_materials=True, include_access=True, viewer_id=user.id)
                        for course in courses
                    ],
                }
            ),
            200,
        )

    courses = Course.query.order_by(Course.created_at.desc()).all()
    return (
        jsonify(
            {
                "success": True,
                "courses": [course.to_dict(include_materials=True) for course in courses],
            }
        ),
        200,
    )


@course_bp.route("", methods=["POST"])
@role_required(User.ROLE_ADMIN, User.ROLE_HEAD_TEACHER, User.ROLE_TEACHER)
def create_course():
    user = current_user()
    data = request.get_json() or {}
    if not str(data.get("name", "")).strip():
        return jsonify({"success": False, "message": "Course name is required"}), 400

    course = Course(
        name=data["name"].strip(),
        description=(data.get("description") or "").strip() or None,
        price=float(data.get("price", 0) or 0),
        folder_id=(data.get("folder_id") or "").strip() or None,
        created_by_id=user.id,
    )
    db.session.add(course)
    db.session.commit()
    return jsonify({"success": True, "message": "Course created", "course": course.to_dict()}), 201


@course_bp.route("/<int:course_id>", methods=["GET"])
@role_required(User.ROLE_ADMIN, User.ROLE_HEAD_TEACHER, User.ROLE_TEACHER, User.ROLE_STUDENT)
def get_course(course_id):
    user = current_user()
    course, error = _course_or_404(course_id)
    if error:
        return error

    if user.role == User.ROLE_STUDENT:
        has_access = Enrollment.query.filter_by(
            user_id=user.id, course_id=course.id, status="active"
        ).first()
        if not has_access:
            return jsonify({"success": False, "message": "You have not purchased this course"}), 403

    include_access = user.role == User.ROLE_STUDENT
    return (
        jsonify(
            {
                "success": True,
                "course": course.to_dict(
                    include_materials=True, include_access=include_access, viewer_id=user.id
                ),
            }
        ),
        200,
    )


@course_bp.route("/<int:course_id>", methods=["PUT"])
@role_required(User.ROLE_ADMIN, User.ROLE_HEAD_TEACHER, User.ROLE_TEACHER)
def update_course(course_id):
    user = current_user()
    course, error = _course_or_404(course_id)
    if error:
        return error
    if not _can_edit_course(user, course):
        return jsonify({"success": False, "message": "You cannot edit this course"}), 403

    data = request.get_json() or {}
    if "name" in data and str(data["name"]).strip():
        course.name = data["name"].strip()
    if "description" in data:
        course.description = (data["description"] or "").strip() or None
    if "price" in data:
        course.price = float(data["price"] or 0)
    if "folder_id" in data:
        course.folder_id = (data["folder_id"] or "").strip() or None

    db.session.commit()
    return jsonify({"success": True, "message": "Course updated", "course": course.to_dict()}), 200


@course_bp.route("/<int:course_id>", methods=["DELETE"])
@role_required(User.ROLE_ADMIN, User.ROLE_HEAD_TEACHER, User.ROLE_TEACHER)
def delete_course(course_id):
    user = current_user()
    course, error = _course_or_404(course_id)
    if error:
        return error
    if not _can_edit_course(user, course):
        return jsonify({"success": False, "message": "You cannot delete this course"}), 403

    db.session.delete(course)
    db.session.commit()
    return jsonify({"success": True, "message": "Course deleted"}), 200


@course_bp.route("/<int:course_id>/materials", methods=["POST"])
@role_required(User.ROLE_ADMIN, User.ROLE_HEAD_TEACHER, User.ROLE_TEACHER)
def create_material(course_id):
    user = current_user()
    course, error = _course_or_404(course_id)
    if error:
        return error
    if not _can_edit_course(user, course):
        return jsonify({"success": False, "message": "You cannot edit this course"}), 403

    data = request.get_json() or {}
    if not str(data.get("title", "")).strip():
        return jsonify({"success": False, "message": "Material title is required"}), 400

    material = CourseMaterial(
        course_id=course.id,
        title=data["title"].strip(),
        description=(data.get("description") or "").strip() or None,
        content=(data.get("content") or "").strip() or None,
        resource_link=(data.get("resource_link") or "").strip() or None,
    )
    db.session.add(material)
    db.session.commit()
    return (
        jsonify({"success": True, "message": "Course material created", "material": material.to_dict()}),
        201,
    )


@course_bp.route("/materials/<int:material_id>", methods=["PUT"])
@role_required(User.ROLE_ADMIN, User.ROLE_HEAD_TEACHER, User.ROLE_TEACHER)
def update_material(material_id):
    user = current_user()
    material = CourseMaterial.query.get(material_id)
    if not material:
        return jsonify({"success": False, "message": "Material not found"}), 404
    if not _can_edit_course(user, material.course):
        return jsonify({"success": False, "message": "You cannot edit this material"}), 403

    data = request.get_json() or {}
    if "title" in data and str(data["title"]).strip():
        material.title = data["title"].strip()
    if "description" in data:
        material.description = (data["description"] or "").strip() or None
    if "content" in data:
        material.content = (data["content"] or "").strip() or None
    if "resource_link" in data:
        material.resource_link = (data["resource_link"] or "").strip() or None

    db.session.commit()
    return jsonify({"success": True, "message": "Material updated", "material": material.to_dict()}), 200


@course_bp.route("/materials/<int:material_id>", methods=["DELETE"])
@role_required(User.ROLE_ADMIN, User.ROLE_HEAD_TEACHER, User.ROLE_TEACHER)
def delete_material(material_id):
    user = current_user()
    material = CourseMaterial.query.get(material_id)
    if not material:
        return jsonify({"success": False, "message": "Material not found"}), 404
    if not _can_edit_course(user, material.course):
        return jsonify({"success": False, "message": "You cannot delete this material"}), 403

    db.session.delete(material)
    db.session.commit()
    return jsonify({"success": True, "message": "Material deleted"}), 200


@course_bp.route("/<int:course_id>/purchase", methods=["POST"])
@role_required(User.ROLE_STUDENT)
def purchase_course(course_id):
    user = current_user()
    course, error = _course_or_404(course_id)
    if error:
        return error

    existing = Enrollment.query.filter_by(user_id=user.id, course_id=course.id).first()
    if existing:
        return jsonify({"success": False, "message": "Course already purchased"}), 409

    enrollment = Enrollment(user_id=user.id, course_id=course.id, status="active")
    db.session.add(enrollment)
    db.session.commit()
    return jsonify({"success": True, "message": "Course purchased successfully"}), 201


@course_bp.route("/<int:course_id>/enrollments", methods=["POST"])
@role_required(User.ROLE_ADMIN)
def assign_course_to_student(course_id):
    course, error = _course_or_404(course_id)
    if error:
        return error

    data = request.get_json() or {}
    student_id = data.get("user_id")
    student = User.query.get(student_id)
    if not student or student.role != User.ROLE_STUDENT:
        return jsonify({"success": False, "message": "Student not found"}), 404

    existing = Enrollment.query.filter_by(user_id=student.id, course_id=course.id).first()
    if existing:
        return jsonify({"success": False, "message": "Student already enrolled"}), 409

    enrollment = Enrollment(user_id=student.id, course_id=course.id, status="active")
    db.session.add(enrollment)
    db.session.commit()
    return jsonify({"success": True, "message": "Student enrolled successfully"}), 201
