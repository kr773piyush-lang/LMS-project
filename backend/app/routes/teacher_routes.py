from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app import db
from app.models import Teacher, User

teacher_bp = Blueprint('teachers', __name__, url_prefix='/api/teachers')

@teacher_bp.route('', methods=['GET'])
@jwt_required()
def get_teachers():
    """Get all teachers"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    teachers = Teacher.query.paginate(page=page, per_page=per_page)
    
    return jsonify({
        'teachers': [{
            'id': t.id,
            'employee_id': t.employee_id,
            'subject': t.subject,
            'user': {
                'first_name': t.user.first_name,
                'last_name': t.user.last_name,
                'email': t.user.email
            }
        } for t in teachers.items],
        'total': teachers.total,
        'pages': teachers.pages
    }), 200

@teacher_bp.route('/<int:teacher_id>', methods=['GET'])
@jwt_required()
def get_teacher(teacher_id):
    """Get teacher by ID"""
    teacher = Teacher.query.get(teacher_id)
    
    if not teacher:
        return jsonify({'message': 'Teacher not found'}), 404
    
    return jsonify({
        'id': teacher.id,
        'employee_id': teacher.employee_id,
        'subject': teacher.subject,
        'user': {
            'first_name': teacher.user.first_name,
            'last_name': teacher.user.last_name,
            'email': teacher.user.email
        },
        'qualification': teacher.qualification,
        'experience_years': teacher.experience_years
    }), 200

@teacher_bp.route('', methods=['POST'])
@jwt_required()
def create_teacher():
    """Create new teacher"""
    data = request.get_json()
    
    if not all(k in data for k in ['username', 'email', 'password', 'first_name', 'last_name', 'employee_id', 'subject']):
        return jsonify({'message': 'Missing required fields'}), 400
    
    # Create user
    user = User(
        username=data['username'],
        email=data['email'],
        password_hash=data['password'],
        first_name=data['first_name'],
        last_name=data['last_name'],
        role='teacher'
    )
    
    db.session.add(user)
    db.session.flush()
    
    # Create teacher record
    teacher = Teacher(
        user_id=user.id,
        employee_id=data['employee_id'],
        subject=data['subject'],
        qualification=data.get('qualification'),
        experience_years=data.get('experience_years', 0)
    )
    
    db.session.add(teacher)
    db.session.commit()
    
    return jsonify({
        'message': 'Teacher created successfully',
        'teacher_id': teacher.id
    }), 201
