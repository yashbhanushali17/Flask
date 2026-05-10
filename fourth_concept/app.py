from flask import Flask ,render_template,request,redirect,url_for,flash

app=Flask(__name__)
app.secret_key="my-secret-key"

@app.route("/",methods=["GET","POST"])
def form():
    if request.method=="POST":
        name=request.form.get("username")
        if not name:
            flash("name cannot be empty!!!")
            return redirect(url_for("form"))
        flash(f"thanks {name},your feedback was saved")
        return render_template("thanku.html",user=name)
    return render_template("form.html")

# @app.route("/thanku")
# def thanku():
#     return render_template("thanku.html")



#code for learn manaul form handling

# @app.route("/feedback",methods=["POST","GET"])
# def feedback():
#     if request.method=="POST":
#         name=request.form.get("username") 
#         msg=request.form.get("msg")
#         return render_template("thanku.html",user=name,msg=msg)
    
#     return render_template("feedback.html") #if our method not is post than we will be on feedback page again

