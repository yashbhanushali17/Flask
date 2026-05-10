# here we will learn flask wtf
from flask_wtf import   FlaskForm
from wtforms import StringField,PasswordField,SubmitField
from wtforms.validators import DataRequired,Email,Length

class registration(FlaskForm):
    name=StringField("full name ",validators=[DataRequired()])
    name=StringField("full name ",validators=[DataRequired(message="name is required")]) #we can show custom messages like me
    # we have to install email validator externally 
    # for install flask wtf we use 
    # pip install flask-wtf

    # than email validator 
    # pip install email_validator
    email=StringField("email",validators=[DataRequired(),Email()]) 
    password=PasswordField("password",validators=[DataRequired(),Length(min=6)])
    submit=SubmitField("register")