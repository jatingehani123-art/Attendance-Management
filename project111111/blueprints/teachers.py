from flask import Blueprint, render_template, request, redirect, flash
from modules.teacher import TeacherDetail
from extension import db

teacher_details_bp = Blueprint('teacher_details', __name__, template_folder='../templates')


@teacher_details_bp.route('/')
def index():
    teachers = TeacherDetail.query.all()
    return render_template('index.html', teachers=teachers)


@teacher_details_bp.route('/add')
def add_page():
    return render_template('add.html')


@teacher_details_bp.route('/save', methods=['POST'])
def save():
    name = request.form.get("name")
    email = request.form.get("email")
    subject = request.form.get("subject")

    if name and email and subject:
        teacher = TeacherDetail(name=name, email=email, subject=subject)
        db.session.add(teacher)
        db.session.commit()
        flash("Teacher added successfully!")

    return redirect('/teacher_details')


@teacher_details_bp.route('/delete/<int:id>')
def delete(id):
    teacher = TeacherDetail.query.get(id)
    db.session.delete(teacher)
    db.session.commit()
    flash("Teacher deleted successfully!")
    return redirect('/teacher_details')


@teacher_details_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    teacher = TeacherDetail.query.get(id)

    if request.method == "POST":
        teacher.name = request.form.get("name")
        teacher.email = request.form.get("email")
        teacher.subject = request.form.get("subject")

        db.session.commit()
        flash("Teacher updated successfully!")
        return redirect('/teacher_details')

    return render_template('edit.html', teacher=teacher)
