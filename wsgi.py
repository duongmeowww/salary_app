# File WSGI cho PythonAnywhere
# Thay đổi path và account_name phù hợp với tài khoản của bạn

import sys
import os

# Thêm thư mục project vào path
path = '/home/YOUR_PYTHONANYWHERE_USERNAME/salary_app'  # Thay YOUR_PYTHONANYWHERE_USERNAME
if path not in sys.path:
    sys.path.append(path)

# Thiết lập biến môi trường
os.environ['FLASK_APP'] = 'run.py'
os.environ['FLASK_ENV'] = 'production'

# Tạo và khởi tạo ứng dụng
from app import create_app, db
from app.models import User
from werkzeug.security import generate_password_hash

app = create_app()

# Tạo database và tài khoản admin khi ứng dụng khởi động
with app.app_context():
    db.create_all()
    if not User.query.filter_by(username='admin').first():
        admin = User(
            username='admin',
            full_name='Quản trị viên',
            password=generate_password_hash('admin123'),
            is_admin=True
        )
        db.session.add(admin)
        db.session.commit()

application = app  # PythonAnywhere yêu cầu biến này có tên là 'application'
