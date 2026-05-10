#this is the file which will launch our app
from app import create_app

app=create_app()

if __name__=="__main__":
    app.run(debug=True)