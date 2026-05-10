#after creating app factory we will create  our database 
from app import db #get db object from app 

#table of task has been created with 3 columns

class Task(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(100),nullable=False)
    status=db.Column(db.String(20),default="Pending")
    user_id=db.Column(db.Integer,db.ForeignKey('user.id'))
class User(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(50),nullable=False)
    password=db.Column(db.String(10),nullable=False)
    tasks=db.relationship('Task',backref='user',lazy=True)

    