from flask import Flask,render_template,request
app = Flask(__name__)
# @app.route('/')
# def home():
#     return render_template('home.html')  # here this will  get my home html page on screen which is stored in template folder where all html files will be stored

@app.route("/")
def login():
    return render_template('login.html')

@app.route('/submit',methods=["POST"])
def submit():
    username=request.form.get('username')  #with this line we are reading the data which is coming from the form and we are storing it in username variable and same for password
    password=request.form.get('password')

    # if username=="harry" and password=="123":
    #     return render_template('welcome.html',name=username)

    #now when u have more than one username and pass than we can make dictionary and store all the username and password in that dictionary and then we can check if the username and password is correct or not
    valid_users={
        'admin':'123',   #now here our username ie key and value will be password
        'harry':'1710',
        'hermonie':'1708',
    }

    if username in valid_users and password== valid_users[username]:
        return render_template("welcome.html",name=username)
    else:
        return "invalid textt"