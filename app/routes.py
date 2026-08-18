from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from . import db
from .models import User, Salary
from .forms import LoginForm, UploadForm
from .utils import parse_salary_excel
import os

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    return redirect(url_for('main.login'))

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        if current_user.is_admin:
            return redirect(url_for('main.admin_dashboard'))
        else:
            return redirect(url_for('main.employee_salary'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            flash('Đăng nhập thành công!', 'success')
            if user.is_admin:
                return redirect(url_for('main.admin_dashboard'))
            else:
                return redirect(url_for('main.employee_salary'))
        else:
            flash('Sai mã nhân viên hoặc mật khẩu.', 'danger')
    return render_template('login.html', form=form)

@bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Đã đăng xuất.', 'info')
    return redirect(url_for('main.login'))

@bp.route('/admin')
@login_required
def admin_dashboard():
    if not current_user.is_admin:
        flash('Bạn không có quyền truy cập.', 'danger')
        return redirect(url_for('main.employee_salary'))
    return render_template('admin_dashboard.html')

@bp.route('/upload', methods=['GET', 'POST'])
@login_required
def upload():
    if not current_user.is_admin:
        flash('Bạn không có quyền.', 'danger')
        return redirect(url_for('main.employee_salary'))
    form = UploadForm()
    if form.validate_on_submit():
        file = form.file.data
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)
        try:
            records = parse_salary_excel(filepath)
        except Exception as e:
            flash(f'Lỗi xử lý file: {str(e)}', 'danger')
            return render_template('upload.html', form=form)
        
        for rec in records:
            user = User.query.filter_by(username=rec['username']).first()
            if not user:
                new_user = User(
                    username=rec['username'],
                    full_name=rec['full_name'],
                    password=generate_password_hash(rec['username']),
                    is_admin=False
                )
                db.session.add(new_user)
                db.session.flush()
                user = new_user
            else:
                user.full_name = rec['full_name']
            
            salary = Salary(
                employee_id=user.id,
                month=rec['month'],
                year=rec['year'],
                basic_salary=rec['basic_salary'],
                allowance=rec['allowance'],
                deduction=rec['deduction'],
                net_salary=rec['net_salary']
            )
            db.session.add(salary)
        
        db.session.commit()
        flash(f'Đã xử lý {len(records)} dòng dữ liệu thành công!', 'success')
        os.remove(filepath)
        return redirect(url_for('main.upload'))
    
    return render_template('upload.html', form=form)

@bp.route('/my-salary')
@login_required
def employee_salary():
    salaries = Salary.query.filter_by(employee_id=current_user.id).order_by(Salary.year.desc(), Salary.month.desc()).all()
    return render_template('employee_salary.html', salaries=salaries)

@bp.route('/admin/all-salaries')
@login_required
def all_salaries():
    if not current_user.is_admin:
        flash('Không có quyền', 'danger')
        return redirect(url_for('main.employee_salary'))
    users = User.query.filter_by(is_admin=False).all()
    return render_template('all_salaries.html', users=users)