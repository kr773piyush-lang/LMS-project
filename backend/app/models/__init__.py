from datetime import datetime

from werkzeug.security import check_password_hash, generate_password_hash

from app import db


class User(db.Model):
    __tablename__ = "users"

    ROLE_ADMIN = "admin"
    ROLE_HEAD_TEACHER = "head_teacher"
    ROLE_TEACHER = "teacher"
    ROLE_STUDENT = "student"

    STATUS_PENDING = "pending"
    STATUS_APPROVED = "approved"
    STATUS_REJECTED = "rejected"

    ROLES = [ROLE_ADMIN, ROLE_HEAD_TEACHER, ROLE_TEACHER, ROLE_STUDENT]
    STATUSES = [STATUS_PENDING, STATUS_APPROVED, STATUS_REJECTED]

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(120), nullable=False)
    last_name = db.Column(db.String(120), nullable=False)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    mob_no = db.Column(db.String(20), nullable=True)
    course_interest = db.Column(db.String(255), nullable=True)
    # subCourse_interest = db.Column(db.String(255), nullable=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(30), nullable=False, default=ROLE_STUDENT)
    status = db.Column(db.String(20), nullable=False, default=STATUS_PENDING)
    is_active = db.Column(db.Boolean, nullable=False, default=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    owned_courses = db.relationship("Course", back_populates="created_by", lazy=True)
    notifications = db.relationship("AdminNotification", back_populates="admin", lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def verify_password(self, password):
        return check_password_hash(self.password_hash, password)

    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()

    def has_any_role(self, *roles):
        return self.role in roles

    def is_admin(self):
        return self.role == self.ROLE_ADMIN

    def is_teacher_level(self):
        return self.role in [self.ROLE_ADMIN, self.ROLE_HEAD_TEACHER, self.ROLE_TEACHER]

    def can_manage_courses(self):
        return self.role in [self.ROLE_ADMIN, self.ROLE_HEAD_TEACHER, self.ROLE_TEACHER]

    def can_view_users(self):
        return self.role in [self.ROLE_ADMIN, self.ROLE_HEAD_TEACHER, self.ROLE_TEACHER]

    def can_login(self):
        return self.is_active and self.status == self.STATUS_APPROVED

    def to_dict(self, include_private=False):
        payload = {
            "id": self.id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "full_name": self.full_name(),
            "username": self.username,
            "email": self.email,
            "mob_no": self.mob_no,
            "course_interest": self.course_interest,
            "role": self.role,
            "status": self.status,
            "is_active": self.is_active,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }
        if include_private:
            payload["password_hash"] = self.password_hash
        return payload


class Course(db.Model):
    __tablename__ = "courses"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(180), nullable=False, index=True)
    description = db.Column(db.Text, nullable=True)
    price = db.Column(db.Float, nullable=False, default=0)
    folder_id = db.Column(db.String(120), nullable=True)
    created_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    created_by = db.relationship("User", back_populates="owned_courses")
    materials = db.relationship(
        "CourseMaterial", back_populates="course", cascade="all, delete-orphan", lazy=True
    )
    enrollments = db.relationship(
        "Enrollment", back_populates="course", cascade="all, delete-orphan", lazy=True
    )

    def to_dict(self, include_materials=False, include_access=False, viewer_id=None):
        payload = {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "price": self.price,
            "folder_id": self.folder_id,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "created_by": {
                "id": self.created_by.id,
                "name": self.created_by.full_name(),
                "role": self.created_by.role,
            }
            if self.created_by
            else None,
            "materials_count": len(self.materials),
            "students_count": len(
                [enrollment for enrollment in self.enrollments if enrollment.status == "active"]
            ),
        }
        if include_materials:
            payload["materials"] = [material.to_dict() for material in self.materials]
        if include_access:
            payload["has_access"] = any(
                enrollment.user_id == viewer_id and enrollment.status == "active"
                for enrollment in self.enrollments
            )
        return payload


class CourseMaterial(db.Model):
    __tablename__ = "course_materials"

    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey("courses.id"), nullable=False, index=True)
    title = db.Column(db.String(180), nullable=False)
    description = db.Column(db.Text, nullable=True)
    content = db.Column(db.Text, nullable=True)
    resource_link = db.Column(db.String(500), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    course = db.relationship("Course", back_populates="materials")

    def to_dict(self):
        return {
            "id": self.id,
            "course_id": self.course_id,
            "title": self.title,
            "description": self.description,
            "content": self.content,
            "resource_link": self.resource_link,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }


class Enrollment(db.Model):
    __tablename__ = "enrollments"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, index=True)
    course_id = db.Column(db.Integer, db.ForeignKey("courses.id"), nullable=False, index=True)
    status = db.Column(db.String(20), nullable=False, default="active")
    purchased_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    __table_args__ = (db.UniqueConstraint("user_id", "course_id", name="uq_user_course"),)

    user = db.relationship("User", backref=db.backref("enrollments", lazy=True))
    course = db.relationship("Course", back_populates="enrollments")

    def to_dict(self):
        return {
            "id": self.id,
            "status": self.status,
            "purchased_at": self.purchased_at.isoformat() if self.purchased_at else None,
            "course": self.course.to_dict() if self.course else None,
        }


class AdminNotification(db.Model):
    __tablename__ = "admin_notifications"

    id = db.Column(db.Integer, primary_key=True)
    admin_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, index=True)
    title = db.Column(db.String(255), nullable=False)
    message = db.Column(db.Text, nullable=False)
    is_read = db.Column(db.Boolean, nullable=False, default=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    admin = db.relationship("User", back_populates="notifications")

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "message": self.message,
            "is_read": self.is_read,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }
