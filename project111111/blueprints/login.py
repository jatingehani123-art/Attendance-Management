from flask import Blueprint, request, redirect, url_for, render_template
from modules.login import User
from extension import db

login_bp = Blueprint('login_bp', __name__, template_folder='../templates')

@login_bp.route('/')
def home():
    return render_template('admin.html')

@login_bp.route('/admin')
def admin():
    return render_template('login.html')

@login_bp.route('/authenticate', methods=['POST'])
def authenticate():
    user = User.query.filter_by(name=request.form.get('nm')).first()
    if user and user.password == request.form.get('pw'):
        return redirect(url_for('login_bp.portal'))
    return redirect(url_for('login_bp.admin'))

@login_bp.route('/portal')
def portal():
    return render_template('portal.html')

@login_bp.route('/add')
def add():
    return render_template('add_user.html')

@login_bp.route('/add_user', methods=['POST'])
def add_user():
    new_name = request.form.get('new_name')
    new_pw = request.form.get('new_pw')

    existing_user = User.query.filter_by(name=new_name).first()
    if existing_user:
        return "<h3>User already exists!</h3><a href='/login/add'>Go Back</a>"

    user = User(new_name, new_pw)
    db.session.add(user)
    db.session.commit()

    return redirect(url_for('login_bp.admin'))
