from flask import Flask,render_template

app=Flask(__name__)

# @app.route("/")
# def student_profile():
#     return render_template("profile.html",name="harry",is_topper=True,subjects=["eng","math","science"])

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")