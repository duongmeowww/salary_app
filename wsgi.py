import sys
import os

project_path = '/home/duong1582004/salary_app'
if project_path not in sys.path:
    sys.path.insert(0, project_path)

from app import create_app, db
from app.models import User, Salary
from werkzeug.security import generate_password_hash

application = create_app()

with application.app_context():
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
        print("Admin created")
