from flask import Flask
from flask import render_template
from flask import request
from flask import redirect, url_for, abort

from datetime import date

from database import Database

app = Flask(__name__)

db = Database()

def validate_stay(pet_id, room_id, check_in, check_out, pet_ids, room_ids):
    error_msg = None

    if not pet_id or not room_id or not check_in or not check_out:
        error_msg = "Alle feltene må fylles ut"
    else:
        try:
            pet_id_int = int(pet_id)
            room_id_int = int(room_id)
            if pet_id_int not in pet_ids or room_id_int not in room_ids:
                error_msg = "Ugyldig ID"
            else:
                check_in_date = date.fromisoformat(check_in)
                check_out_date = date.fromisoformat(check_out)
                if check_in_date >= check_out_date:
                    error_msg = "Utsjekkingsdatoen må være etter innsjekkingsdatoen."
        except ValueError:
            error_msg = "En eller flere ID-er eller datoer er ugyldige."

    if error_msg is None:
        return (None, (pet_id_int, room_id_int, check_in_date, check_out_date))
    else:
        return (error_msg, None)

@app.route("/")
def index():
    stays = db.get_stays()
    return render_template("index.html", stays=stays)


@app.route("/add", methods=["GET", "POST"])
def add_stay():
    pets = db.get_pets()
    rooms = db.get_rooms()

    pet_ids = []
    for ids in pets:
        pet = ids[0]
        pet_ids.append(pet)

    room_ids = []
    for ids in rooms:
        room = ids[0]
        room_ids.append(room)

    error_msg = None

    if request.method == "POST":
        pet_id = request.form.get("pet")
        room_id = request.form.get("room")
        check_in = request.form.get("checkIn")
        check_out = request.form.get("checkOut")

        error_msg, validated_values = validate_stay(pet_id, room_id, check_in, check_out, pet_ids, room_ids)

        if error_msg is None:
            pet_id_int, room_id_int, check_in_date, check_out_date = validated_values
            overlapping_stays = db.check_room_availability(room_id_int, check_in_date, check_out_date)
            if overlapping_stays:
                error_msg = "Rommet er opptatt i den valgte perioden"

        if error_msg is None:
            db.insert_stay(pet_id_int, room_id_int, check_in_date, check_out_date)
            return redirect(url_for('index'))

    return render_template("add_stay.html", pets=pets, rooms=rooms, error_msg=error_msg)

@app.route("/edit/<int:stay_id>", methods=["GET", "POST"])
def edit_stay(stay_id):
    stay = db.get_stay(stay_id)
    if stay is None:
        abort(404)

    pets = db.get_pets()
    rooms = db.get_rooms()

    pet_ids = []
    for ids in pets:
        pet = ids[0]
        pet_ids.append(pet)

    room_ids= []
    for ids in rooms:
        room = ids[0]
        room_ids.append(room)

    error_msg = None

    if request.method == "POST":
        pet_id = request.form.get("pet")
        room_id = request.form.get("room")
        check_in = request.form.get("checkIn")
        check_out = request.form.get("checkOut")

        error_msg, validated_values = validate_stay(pet_id, room_id, check_in, check_out, pet_ids, room_ids)

        if error_msg is None:
            pet_id_int, room_id_int, check_in_date, check_out_date = validated_values
            overlapping_stays = db.check_room_availability(room_id_int, check_in_date, check_out_date, stay_id)
            if overlapping_stays:
                error_msg = "Rommet er opptatt i den valgte perioden"

        if error_msg is None:
            db.update_stay(stay_id, pet_id_int, room_id_int, check_out_date, check_in_date)
            return redirect(url_for('index'))

    return render_template("edit_stay.html", stay=stay, pets=pets, rooms=rooms, error_msg=error_msg)

@app.route("/delete/<int:stay_id>", methods = ["POST"])
def delete_stay(stay_id):
        stay = db.get_stay(stay_id)

        if stay is None:
            abort(404)

        db.delete_stay(stay_id)
        return redirect(url_for('index'))