from flask import Blueprint, render_template, request, redirect, url_for
from extension import db
from datetime import datetime
from modules.attendence import Attend
from modules.student import StudentProfile

attend_bp = Blueprint('attend_bp', __name__, template_folder='templates')

@attend_bp.route("/", methods=["GET"])
def attendance_form():
    students = StudentProfile.query.all()
    return render_template("attendance.html", students=students)

@attend_bp.route("/attendance", methods=["POST"])
def save_attendance():
    selected_date = datetime.strptime(


        
        request.form.get("date"), "%Y-%m-%d"
    ).date()

    for s in StudentProfile.query.all():
        status = request.form.get(f"student_{s.id}")
        if status:
            db.session.add(Attend(s.id, selected_date, status))

    db.session.commit()
    return redirect(url_for("attend_bp.attendance_list"))

@attend_bp.route("/attendance-list")
def attendance_list():
    records = Attend.query.order_by(Attend.date.desc()).all()
    return render_template("attendance_list.html", records=records)
