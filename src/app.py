import os
from flask import Flask
from flask_migrate import Migrate
from flask_cors import CORS
from models import db
from dotenv import load_dotenv
from routes import task_bp

load_dotenv()

app = Flask(__name__)
app.config['DEBUG'] = True
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URI')

db.init_app(app)
Migrate(app, db) # db init, db migrate, db upgrade, db downgrade
CORS(app)

app.register_blueprint(task_bp, url_prefix="/todos")

if __name__ == '__main__':
    app.run()