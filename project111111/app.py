from flask import Flask
from extension import db
from flask_cors import CORS
app = Flask(__name__)
app.secret_key = "secret123"
CORS(app)
# Database Config
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///school.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize DB
db.init_app(app)

# --- IMPORTS ---
# Ensure these folder names match EXACTLY (case-sensitive!)
from modules.student import StudentProfile 
from modules.attendence import Attend  # Double check spelling: 'attendance'?
from modules.courses import Course
from modules.teacher import TeacherDetail

from blueprints.students import student_bp
from blueprints.teachers import teacher_details_bp
from blueprints.attendence import attend_bp
from blueprints.login import login_bp
from blueprints.Cources import courses_bp # Double check capitalization: 'courses'?

# --- REGISTRATION ---
app.register_blueprint(login_bp, url_prefix='/login')
app.register_blueprint(student_bp, url_prefix='/students')
app.register_blueprint(teacher_details_bp, url_prefix='/teacher_details')
app.register_blueprint(attend_bp, url_prefix='/attendance')
app.register_blueprint(courses_bp, url_prefix='/courses')

# --- ROOT ROUTE (Fixes your 404) ---
@app.route('/')
def index():
    return "Welcome! Please go to <a href='/login'>/login</a> to start."

# --- DB CREATION ---
with app.app_context():
    db.create_all()
    print("Database tables created successfully!")

if __name__ == "__main__":
    app.run(debug=True)