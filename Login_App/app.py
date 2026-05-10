from flask import Flask , request,redirect,url_for,session,Response

app=Flask(__name__)
app.secret_key="supersecret" # when we work with session like when we use session for store user data in session its necessery to define secret key for flask so we can use session securely  like we can maintain screcasy and privacy that not any other person can modify or see session info from outside

#so with the help of secret key we can lock our session and that screct key we defined like here it is supersecret will only be known by flask
#we cant use session without secret key


#here we will create home login page
@app.route("/",methods=["GET","POST"]) # we gonna use both methods we gonna send data to server like username and pass with post
def login():
    if request.method=="POST": #this will check that we method is post than we need to get username and pass from user and send it to server
        username=request.form.get("username") #this will take username from user
        password=request.form.get("password")

        if username=="admin" and password=="1710":
              #here we will check username and pass are correct or not
            session["user"]=username # this will store info  of user across the pages 
            return redirect(url_for("welcome")) #now if user enter correct username and pass user will redirect to welcome page and info will be stored in session
        else:

            return Response("not valid credentials" , mimetype="text/plain") #if user enter incorrect pass or user this response will be sended to user #mimetype is use to tell browser that browser will send plan text if we want to show html we dont have to write this mimetype coz response automatically send html response
        
        #now like we said every function should return something so this login function have to return something which will be our login html form

    return '''
                <h2> Login Page </h2>
                <form method="POST">
                    username:<input type="text" name="username" placeholder="enter username"><br><br>
                    password:<input type="password" placeholder="enter pass" name="password"><br><br>
                    <button type="submit" name="submit">submit</button>
                </form>

'''

@app.route("/welcome") #now we need to create welcome page where user will redirect after login
def welcome():
    if"user" in session: # IF our our data wil be in session means we logged in than only thia func will run #we use user inside session coz we named user in session where username is stored
        #now we are giving button for logout too so we will give  url_for that 
        return f'''
            <h2>welcome, {session["user"]}!</h2>
            <a href={url_for('logout')}>Logout</a>
'''
    #now this function also have to return something so welcome func will return to login page again
    return redirect(url_for("login"))


#now how logout will work here we wil define it

@app.route("/logout")
def logout():
    #now user is logging out so we need to remove data from session and have to redirect it to login page
    session.pop("user",None) #this will remove data stored in user #if there is no data in user none will protect from error

    return redirect(url_for("login")) 

