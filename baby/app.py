from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)


client = MongoClient("mongodb+srv://singarivenkatarangalakshmi:lucky_1227@cluster.yag0s4a.mongodb.net/?appName=Cluster")
db = client["college"]
collection = db["students"]


@app.route('/')
def home():
    students = collection.find()
    return render_template("main.html", students=students)


@app.route('/add')
def add():
    return render_template("add.html")


@app.route('/insert', methods=["POST"])
def insert():
    name = request.form.get("name")
    branch = request.form.get("branch")
    section = request.form.get("section")
    roll_no = request.form.get("roll_no")

    data = {
        "name": name,
        "branch": branch,
        "section": section,
        "roll_no": roll_no
    }

    collection.insert_one(data)
    return redirect('/')


@app.route('/delete/<id>')
def delete(id):
    collection.delete_one({"_id": ObjectId(id)})
    return redirect('/')


@app.route('/edit/<id>')
def edit(id):
    student = collection.find_one({"_id": ObjectId(id)})
    return render_template("edit.html", student=student)


@app.route('/update/<id>', methods=["POST"])
def update(id):
    name = request.form.get("name")
    branch = request.form.get("branch")
    section = request.form.get("section")
    roll_no = request.form.get("roll_no")

    collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": {
            "name": name,
            "branch": branch,
            "section": section,
            "roll_no": roll_no
        }}
    )

    return redirect('/')

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)