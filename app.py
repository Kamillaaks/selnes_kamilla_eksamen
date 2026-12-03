from flask import Flask
from flask import render_template
from flask import request

from datetime import date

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
    error_msg = None

    if request.method == "POST":
        pet_id = request.form.get("pet")
        room_id = request.form.get("room")
        check_in = request.form.get("checkIn")
        check_out = request.form.get("checkOut")

        print(pet_id, room_id, check_in, check_out)

        if not pet_id or not room_id or not check_in or not check_out:
            error_msg = "Alle feltene må fylles ut"
        else:
            try:
                check_in_date = date.fromisoformat(check_in)
                check_out_date = date.fromisoformat(check_out)
                if check_in_date >= check_out_date:
                     error_msg = "Utsjekkingsdatoen må være etter innsjekkingsdatoen."
            except ValueError:
                error_msg = "En eller begge datoene er ugyldige."

    return render_template("add_stay.html", pets=pets, rooms=rooms, error_msg=error_msg)
