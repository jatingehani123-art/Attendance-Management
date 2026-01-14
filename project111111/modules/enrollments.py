# from extension import db
# from datetime import datetime

# # Define the association table for many-to-many relationship
# enrollments = db.Table('enrollments',
#     db.Column('student_id', db.Integer, db.ForeignKey('student_profile.id'), primary_key=True),
#     db.Column('course_id', db.Integer, db.ForeignKey('courses.id'), primary_key=True),
#     db.Column('enrolled_date', db.DateTime, default=datetime.utcnow)
# )