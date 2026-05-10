#at first we gonna  make our app factory where we will make function that will create your flask app here
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db=SQLAlchemy() #creation of database object globally

def create_app():
    app=Flask(__name__)
    app.config['SECRET_KEY']='your-secret-key'
    app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///todo.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

    db.init_app(app)#connect db with app

    from app.routes.auth import auth_bp
    from app.routes.task import tasks_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(tasks_bp)

    return app