from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
import os
import sys

# Thêm parent directory vào path để import config
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

db = SQLAlchemy()
login_manager = LoginManager()

# Import User để dùng trong user_loader (tránh circular import)
from .models import User

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

def create_app(config_name=None):
    app = Flask(__name__)

    # Nếu không có config_name, lấy từ biến môi trường hoặc mặc định 'development'
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'development')

    # Import cấu hình từ config.py
    if config_name == 'production':
        from config import ProductionConfig
        app.config.from_object(ProductionConfig)
    elif config_name == 'testing':
        from config import TestingConfig
        app.config.from_object(TestingConfig)
    else:
        from config import DevelopmentConfig
        app.config.from_object(DevelopmentConfig)

    # Tạo thư mục upload
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'login'

    from . import routes
    app.register_blueprint(routes.bp)

    # 🚨 QUAN TRỌNG: Phải trả về app
    return app
