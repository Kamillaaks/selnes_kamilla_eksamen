from flask import Flask
from flask import render_template

from database import Database

app = Flask(__name__)

db = Database()

@app.route("/")
def index():
    stays = db.get_stays()
    return render_template("index.html", stays=stays)
