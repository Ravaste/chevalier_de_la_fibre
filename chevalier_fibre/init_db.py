import os
from flask import Flask
from app.models import db

def init():
    app = Flask(__name__)
    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'instance', 'game.db')
    
    if not os.path.exists('instance'): os.makedirs('instance')
    
    db.init_app(app)
    with app.app_context():
        db.create_all()
        print("✅ Base de données SQL initialisée dans /instance/game.db")

if __name__ == "__main__":
    init()