# @app.route('/students/<int:student_id>/enroll', methods=['POST'])
# def enroll_student(student_id):
#     student = Student.query.get_or_404(student_id)
#     course_id = request.form.get('course_id')
    
#     if course_id:
#         course = Course.query.get(course_id)
#         if course and course not in student.courses:
#             student.courses.append(course)
#             db.session.commit()
#             enrolled_course_ids = [c.id for c in student.courses]
#             available_courses = Course.query.filter(~Course.id.in_(enrolled_course_ids)).all() if enrolled_course_ids else Course.query.all()
#             return render_template_string(STUDENT_DETAIL_TEMPLATE, student=student, 
#                                         available_courses=available_courses,
#                                         message="Successfully enrolled in course!", success=True)
    
#     return redirect(url_for('student_detail', id=student_id))

# @app.route('/students/<int:student_id>/unenroll/<int:course_id>', methods=['POST'])
# def unenroll_student(student_id, course_id):
#     student = Student.query.get_or_404(student_id)
#     course = Course.query.get_or_404(course_id)
    
#     if course in student.courses:
#         student.courses.remove(course)
#         db.session.commit()
    
#     return redirect(url_for('student_detail', id=student_id))