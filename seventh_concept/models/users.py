from flask_sqlalchemy import SQLAlchemy

db=SQLAlchemy()

class User(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String,nullable=False)
    email=db.Column(db.String,unique=True)
    posts=db.relationship('Post',backref='author',lazy=True)

#5 queries imp to know

# add ,commit ,filter ,all ,get