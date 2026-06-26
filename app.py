


from flask import Flask , render_template , redirect , request , url_for 

from flask_sqlalchemy import SQLAlchemy 

app = Flask(__name__)


app.config["SQLALCHEMY_DATABASE_URI"] = 'mysql+pymysql://root:mani8778@localhost/Fastapi'

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


db = SQLAlchemy(app)


#model 

class student(db.Model) :

    __tablename__ = "stud_data"

    id = db.Column(db.Integer , primary_key = True) 
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))



with app.app_context():
    db.create_all()



#read 

@app.route("/") 

def home() :

    stud = student.query.all()

    return render_template("home.html" , stud_data = stud)


#add

@app.route("/add" , methods = ["POST"]) 

def add() :

    name = request.form["name"]

    email = request.form["email"]

    stud = student(name = name , email = email) 

    db.session.add(stud) 

    db.session.commit()


    return redirect(url_for('home'))




#update 

@app.route("/update/<int:id>", methods = ["POST"])

def update(id) :

    stud = student.query.get(id)

    stud.name =  request.form["name"]

    stud.email =  request.form["email"]

    db.session.commit()

    return redirect(url_for('home'))



#delete 


@app.route("/delete/<int:id>")

def delete(id) :

    stud = student.query.get(id)

    db.session.delete(stud)

    db.session.commit()

    return redirect(url_for("home"))



if __name__ == "__main__" :

    app.run(debug=True)









