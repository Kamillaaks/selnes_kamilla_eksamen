from flask import Flask
from flask import render_template
from flask import request

from database import Database

app = Flask(__name__)

db = Database()

@app.route("/")
def index():
    stays = db.get_stays()
    return render_template("index.html", stays=stays)

@app.route("/add", methods=["GET", "POST"])
def add_stay():
    pets = db.get_pets()
    rooms = db.get_rooms()

    if request.method == "POST":
        pet_id = request.form["pet"]
        print(pet_id)

    return render_template("add_stay.html", pets=pets, rooms=rooms)
