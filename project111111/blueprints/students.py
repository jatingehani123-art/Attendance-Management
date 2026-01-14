from flask import Blueprint, request, jsonify
from modules.student import StudentProfile
from modules.courses import Course
from extension import db
from datetime import datetime

student_bp = Blueprint('student', __name__)

# -------------------------------------------------
# STUDENT LIST (API)
# -------------------------------------------------
@student_bp.route('/', methods=['GET'])
def index():
    profiles = StudentProfile.query.all()
    # Serialize the list of objects into a list of dictionaries
    data = []
    for s in profiles:
        data.append({
            "id": s.id,
            "first_name": s.first_name,
            "last_name": s.last_name,
            "age": s.age,
            # Convert date to string for JSON compatibility
            "joining_date": s.joining_date.isoformat() if s.joining_date else None
        })
    return jsonify(data), 200

# -------------------------------------------------
# ADD STUDENT (API)
# -------------------------------------------------
# Note: You don't need a GET route for "add page" anymore. 
# React handles the UI. You only need the POST route to save.

@student_bp.route('/add', methods=["POST"])
def save():
    # Expecting JSON data from React
    data = request.get_json()
    
    joining_date = data.get("joining_date")
    if joining_date:
        joining_date = datetime.strptime(joining_date, "%Y-%m-%d").date()

    student = StudentProfile(
        data.get("first_name"),
        data.get("last_name"),
        int(data.get("age")),
        joining_date
    )

    db.session.add(student)
    db.session.commit()

    return jsonify({"message": "Student created", "id": student.id}), 201

# -------------------------------------------------
# GET SINGLE STUDENT DATA (For Edit/Detail View)
# -------------------------------------------------
@student_bp.route('/<int:id>', methods=["GET"])
def get_student(id):
    student = StudentProfile.query.get_or_404(id)

    # Serialize Enrolled Courses
    enrolled_courses = [
        {"id": c.id, "name": c.name} for c in student.courses
    ]
    enrolled_ids = [c.id for c in student.courses]

    # Calculate Available Courses
    if enrolled_ids:
        available_objs = Course.query.filter(~Course.id.in_(enrolled_ids)).all()
    else:
        available_objs = Course.query.all()

    available_courses = [
        {"id": c.id, "name": c.name} for c in available_objs
    ]

    # Return one consolidated object for the React Component
    return jsonify({
        "student": {
            "id": student.id,
            "first_name": student.first_name,
            "last_name": student.last_name,
            "age": student.age,
            "joining_date": student.joining_date.isoformat() if student.joining_date else None
        },
        "enrolled_courses": enrolled_courses,
        "available_courses": available_courses
    }), 200

# -------------------------------------------------
# UPDATE STUDENT
# -------------------------------------------------
@student_bp.route('/<int:id>', methods=["PUT"])
def update_student(id):
    student = StudentProfile.query.get_or_404(id)
    data = request.get_json()

    student.first_name = data.get("first_name", student.first_name)
    student.last_name = data.get("last_name", student.last_name)
    if "age" in data:
        student.age = int(data.get("age"))

    if "joining_date" in data:
        jd = data.get("joining_date")
        if jd:
            student.joining_date = datetime.strptime(jd, "%Y-%m-%d").date()

    db.session.commit()
    return jsonify({"message": "Student updated successfully"}), 200

# -------------------------------------------------
# DELETE STUDENT
# -------------------------------------------------
@student_bp.route('/<int:id>', methods=["DELETE"])
def delete(id):
    student = StudentProfile.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return jsonify({"message": "Student deleted successfully"}), 200

# -------------------------------------------------
# ENROLL STUDENT
# -------------------------------------------------
@student_bp.route('/<int:student_id>/enroll', methods=['POST'])
def enroll_student(student_id):
    data = request.get_json()
    course_id = data.get("course_id")
    
    student = StudentProfile.query.get_or_404(student_id)
    course = Course.query.get(course_id)

    if not course:
        return jsonify({"error": "Course not found"}), 404

    if course in student.courses:
        return jsonify({"message": "Student already enrolled"}), 409 # Conflict

    student.courses.append(course)
    db.session.commit()
    
    return jsonify({"message": f"Enrolled in {course.name}", "course": {"id": course.id, "name": course.name}}), 200

# -------------------------------------------------
# UNENROLL STUDENT
# -------------------------------------------------
@student_bp.route('/<int:student_id>/unenroll/<int:course_id>', methods=['DELETE'])
def unenroll_student(student_id, course_id):
    student = StudentProfile.query.get_or_404(student_id)
    course = Course.query.get_or_404(course_id)

    if course in student.courses:
        student.courses.remove(course)
        db.session.commit()
        return jsonify({"message": f"Unenrolled from {course.name}"}), 200
    
    return jsonify({"error": "Student not enrolled in this course"}), 400