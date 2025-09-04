#PYTHON PORTION - sends data at http://127.0.0.1:4667/
#FLASK - web framework in python
#SQLALCHEMY - database tool kit and object relation mapper
#
from flask import Flask                     
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS #Cross-origin Resource sharing

# create a flask obj __name__ 
app = Flask(__name__)
#configures the databaseto use SQLite database file since we use that
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///test.db"
#links flask to an SQLACHEMY obj
db = SQLAlchemy(app)
#allows CORS so you can make requestws to API
CORS(app)

#defines a User database table with SQLACADEMY
class User(db.Model):
    # sets primary key as id
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50))

#Binds the root URL ("/") to the hello() function
@app.route("/")
def hello():
    return "HELLO WORLD!"

#If running directly, start the Flask app server
if __name__ == "__main__":
    app.run(debug=True, port=4667)