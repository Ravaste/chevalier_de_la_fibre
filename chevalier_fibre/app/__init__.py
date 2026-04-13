import os
from flask import Flask
from .models import db # Import depuis models

def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config['SECRET_KEY'] = 'sae_knight_2026'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(app.instance_path, 'game.db')
    app.config['SQLALCHEMY_BINDS'] = {
        'mariadb': 'mysql+pymysql://chevalier:abc@localhost/escape_game' 
    }
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    if not os.path.exists(app.instance_path): os.makedirs(app.instance_path)

    db.init_app(app) 

    from .blueprints.main.routes import main_bp
    from .blueprints.admin.routes import admin_bp
    app.register_blueprint(main_bp)
    app.register_blueprint(admin_bp)

    return app