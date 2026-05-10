from forms import registration  #we imported registration function from forms.py
from flask import Flask,render_template,redirect,request,url_for,flash

app=Flask(__name__)
app.secret_key="mykey"

@app.route("/",methods=["POST","GET"])
def register():
    form=registration()
    if form.validate_on_submit():

        #read all data
        name=form.name.data
        email=form.email.data

        flash(f"welcome {name} ! u registered successfully")
        return redirect(url_for("success"))
    return render_template("register.html",form=form)


@app.route("/success")
def success():
    return render_template("success.html")