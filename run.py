from app import create_app, db
from app.models import User, Salary
from werkzeug.security import generate_password_hash

app = create_app()

@app.shell_context_processor
def make_shell_context():
    return {'db': db, 'User': User, 'Salary': Salary}

if __name__ == '__main__':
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
            print("Tạo tài khoản admin: username=admin, password=admin123")
    app.run(debug=True, host='0.0.0.0', port=5000)  # thêm host và port