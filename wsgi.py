# File WSGI cho PythonAnywhere
# Dùng đường dẫn thực tế của project để không cần sửa theo username

import os
import sys

# Thêm thư mục project vào sys.path theo vị trí của file wsgi.py
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
if PROJECT_DIR not in sys.path:
    sys.path.insert(0, PROJECT_DIR)

# Thiết lập biến môi trường
os.environ['FLASK_APP'] = 'run.py'
os.environ['FLASK_ENV'] = 'production'

# Tạo và khởi tạo ứng dụng
from app import create_app, db
from app.models import User
from werkzeug.security import generate_password_hash

app = create_app('production')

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

application = app
