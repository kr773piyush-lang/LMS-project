from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Student, User, Class

student_bp = Blueprint('students', __name__, url_prefix='/api/students')

@student_bp.route('', methods=['GET'])
@jwt_required()
def get_students():
    """Get all students"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    students = Student.query.paginate(page=page, per_page=per_page)
    
    return jsonify({
        'students': [{
            'id': s.id,
            'roll_number': s.roll_number,
            'user': {
                'first_name': s.user.first_name,
                'last_name': s.user.last_name,
                'email': s.user.email
            },
            'class': s.assigned_class.name if s.assigned_class else None
        } for s in students.items],
        'total': students.total,
        'pages': students.pages
    }), 200

@student_bp.route('/<int:student_id>', methods=['GET'])
@jwt_required()
def get_student(student_id):
    """Get student by ID"""
    student = Student.query.get(student_id)
    
    if not student:
        return jsonify({'message': 'Student not found'}), 404
    
    return jsonify({
        'id': student.id,
        'roll_number': student.roll_number,
        'user': {
            'first_name': student.user.first_name,
            'last_name': student.user.last_name,
            'email': student.user.email
        },
        'class': student.assigned_class.name if student.assigned_class else None,
        'phone': student.phone,
        'address': student.address
    }), 200

@student_bp.route('', methods=['POST'])
@jwt_required()
def create_student():
    """Create new student"""
    data = request.get_json()
    
    if not all(k in data for k in ['username', 'email', 'password', 'first_name', 'last_name', 'roll_number']):
        return jsonify({'message': 'Missing required fields'}), 400
    
    # Create user
    user = User(
        username=data['username'],
        email=data['email'],
        password_hash=data['password'],
        first_name=data['first_name'],
        last_name=data['last_name'],
        role='student'
    )
    
    db.session.add(user)
    db.session.flush()
    
    # Create student record
    student = Student(
        user_id=user.id,
        roll_number=data['roll_number'],
        class_id=data.get('class_id'),
        phone=data.get('phone'),
        address=data.get('address'),
        parent_name=data.get('parent_name'),
        parent_phone=data.get('parent_phone')
    )
    
    db.session.add(student)
    db.session.commit()
    
    return jsonify({
        'message': 'Student created successfully',
        'student_id': student.id
    }), 201

@student_bp.route('/<int:student_id>', methods=['PUT'])
@jwt_required()
def update_student(student_id):
    """Update student"""
    student = Student.query.get(student_id)
    
    if not student:
        return jsonify({'message': 'Student not found'}), 404
    
    data = request.get_json()
    
    if 'phone' in data:
        student.phone = data['phone']
    if 'address' in data:
        student.address = data['address']
    if 'class_id' in data:
        student.class_id = data['class_id']
    
    db.session.commit()
    
    return jsonify({'message': 'Student updated successfully'}), 200

@student_bp.route('/<int:student_id>', methods=['DELETE'])
@jwt_required()
def delete_student(student_id):
    """Delete student"""
    student = Student.query.get(student_id)
    
    if not student:
        return jsonify({'message': 'Student not found'}), 404
    
    db.session.delete(student)
    db.session.commit()
    
    return jsonify({'message': 'Student deleted successfully'}), 200
