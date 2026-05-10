from flask import Blueprint,render_template,redirect,request,url_for,flash,session
from app import db
from app.models import User
auth_bp= Blueprint('auth',__name__)
 
# USER_CREDENTIALS = {
#     'username':'harry',
#     'password':"1710"
# }

@auth_bp.route('/register',methods=["GET","POST"])
def register():
    if 'user' in session:
        return redirect(url_for('task.view_tasks'))

    if request.method=="POST":
        username=request.form.get("username")
        password =request.form.get("password")

        user=User.query.filter_by(username=username).first() #this will check if user exist in database or not

        if user :
          flash("username is already exists","danger")
          return redirect(url_for('auth.register'))  
        
        new_user=User(username=username,password=password)
        db.session.add(new_user)
        db.session.commit()

        flash("registration has been done successfully!","success")
        return redirect(url_for('auth.login'))
    return render_template('register.html')

  

@auth_bp.route('/login',methods=["GET","POST"])
def login():
    if 'user' in session:
        return redirect(url_for("task.view_tasks"))

        
    if request.method=="POST":
        username=request.form.get("username")
        password=request.form.get("password")
        user=User.query.filter_by(username=username).first()
        if user and user.password ==password:
            session["user"]=username
            session["user_id"]=user.id
            flash("login successfull","success")
            return redirect(url_for("task.view_tasks"))
           
        else:
            flash("invalid username or password","danger")
    return render_template('login.html')


@auth_bp.route("/logout")
def logout():
    # session.pop('user',None)
    session.clear()
    flash("logged out",'info')
    return redirect(url_for('auth.login'))


