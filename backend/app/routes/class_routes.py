from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app import db
from app.models import Class, Student

class_bp = Blueprint('classes', __name__, url_prefix='/api/classes')

@class_bp.route('', methods=['GET'])
@jwt_required()
def get_classes():
    """Get all classes"""
    classes = Class.query.all()
    
    return jsonify({
        'classes': [{
            'id': c.id,
            'name': c.name,
            'section': c.section,
            'total_strength': c.total_strength,
            'students_count': len(c.students)
        } for c in classes]
    }), 200

@class_bp.route('/<int:class_id>', methods=['GET'])
@jwt_required()
def get_class(class_id):
    """Get class by ID with students"""
    cls = Class.query.get(class_id)
    
    if not cls:
        return jsonify({'message': 'Class not found'}), 404
    
    return jsonify({
        'id': cls.id,
        'name': cls.name,
        'section': cls.section,
        'total_strength': cls.total_strength,
        'students': [{
            'id': s.id,
            'roll_number': s.roll_number,
            'name': f"{s.user.first_name} {s.user.last_name}"
        } for s in cls.students]
    }), 200

@class_bp.route('', methods=['POST'])
@jwt_required()
def create_class():
    """Create new class"""
    data = request.get_json()
    
    if not all(k in data for k in ['name', 'section']):
        return jsonify({'message': 'Missing required fields'}), 400
    
    cls = Class(
        name=data['name'],
        section=data['section'],
        class_teacher_id=data.get('class_teacher_id'),
        total_strength=data.get('total_strength', 0)
    )
    
    db.session.add(cls)
    db.session.commit()
    
    return jsonify({
        'message': 'Class created successfully',
        'class_id': cls.id
    }), 201

@class_bp.route('/<int:class_id>', methods=['PUT'])
@jwt_required()
def update_class(class_id):
    """Update class"""
    cls = Class.query.get(class_id)
    
    if not cls:
        return jsonify({'message': 'Class not found'}), 404
    
    data = request.get_json()
    
    if 'name' in data:
        cls.name = data['name']
    if 'section' in data:
        cls.section = data['section']
    if 'total_strength' in data:
        cls.total_strength = data['total_strength']
    
    db.session.commit()
    
    return jsonify({'message': 'Class updated successfully'}), 200
