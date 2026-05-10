from flask import Flask ,request

app=Flask(__name__)#we created and website 

@app.route("/")#decorator here we created route when user vistit home page below function will run , with this app route decorator we can attach function with the pages like we did below 
def home():
    return "Hello, World! This is my first Flask app."

@app.route("/about")#we created about page
def about():
    return "This is the about page of my Flask app."

@app.route("/contact")#we created contact page
def contact():
    return "This is the contact page."

#always name routes with unique names
#routes should be readable and simple like product ,contact etc.. not prd , con  etc..
#every route  should return something or your flask app will give error

@app.route("/submit",methods=["GET","POST"])  #here we created a route for submit like when user click on submit the methods will be seen that which method has been asked we have to import request so we can see what browser requested to server to get the data or send means post the data

#inshort get is mostly use for see page load the page and post is use to send data to server

def submit():
    if request.method=="POST": # now request means a box which hold the details given by user where there will be label method where it checks that user use get or post
        return "data sended to server"

    else:
        return"data recived from server means GET method"
    


