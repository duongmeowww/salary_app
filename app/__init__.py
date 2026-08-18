from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
import os
import sys

# Thêm parent directory vào path để import config
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

db = SQLAlchemy()
login_manager = LoginManager()
from .models import User

@login_manager.user_loader
def load_user(user_id):
    # Flask-Login truyền vào user_id dạng string.
    # Hàm này có nhiệm vụ trả về object User tương ứng hoặc None nếu không tìm thấy.
    return User.query.get(int(user_id)) 

def create_app(config_name=None):
    app = Flask(__name__)
    
    # Nếu không cấu hình, sử dụng FLASK_ENV hoặc mặc định là 'development'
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
    
    # Tạo upload folder
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'login'

    from . import routes
    app.register_blueprint(routes.bp)

    return app