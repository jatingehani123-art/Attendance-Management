from flask import Blueprint, request, redirect, url_for, render_template
from modules.courses import Course
from modules.teacher import TeacherDetail
from extension import db

courses_bp = Blueprint('courses_bp', __name__, template_folder='../templates')

@courses_bp.route('/')
def courses_page():
    courses = Course.query.all()
    teachers = TeacherDetail.query.all()
    return render_template("courses_TEMPLATE.html", courses=courses, teachers=teachers)

@courses_bp.route('/<int:id>')
def course_detail(id):
    course = Course.query.get_or_404(id)
    return render_template("COURSE_DETAIL_TEMPLATE.html", course=course)

@courses_bp.route('/add', methods=['POST'])
def add_course():
    name = request.form.get('name')
    if not name:
        return redirect(url_for('courses_bp.courses_page'))

    teacher_id = request.form.get('teacher_id')
    teacher_id = int(teacher_id) if teacher_id and teacher_id.isdigit() else None

    course = Course(
        name=name,
        description=request.form.get('description', ''),
        teacher_id=teacher_id
    )

    db.session.add(course)
    db.session.commit()

    return redirect(url_for('courses_bp.courses_page'))

@courses_bp.route('/delete/<int:id>', methods=['POST'])
def delete_course(id):
    course = Course.query.get_or_404(id)
    db.session.delete(course)
    db.session.commit()
    return redirect(url_for('courses_bp.courses_page'))
