#this is moduele of python which shows that this app folder is not empty there is file in it.this holds specials functions such as create app
from flask import Flask
from routes.auth import auth_bp #for example its login blueprint
def create_app():
    app=Flask(__name__)
    app.secret_key="my_key"
    app.register_blueprint(auth_bp)


    return app