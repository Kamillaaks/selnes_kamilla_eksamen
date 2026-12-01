import mysql.connector
from mysql.connector import errorcode

import os
from dotenv import load_dotenv

load_dotenv()

class Database:
    def connect(self):
        try:
            cnx = mysql.connector.connect(user=os.getenv("DB_USER"), password=os.getenv("DB_PASSWORD"),
                                          host=os.getenv("DB_HOST"),
                                          port=int(os.getenv("DB_PORT")),
                                          database=os.getenv("DB_NAME"))
        except mysql.connector.Error as err:
            if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
                print("Feil passord eller brukernavn")
            elif err.errno == errorcode.ER_BAD_DB_ERROR:
                print("Databasen eksisterer ikke")
            else:
                print(err)
        else:
            return cnx

    def get_stays(self):
        sql = (
            "SELECT s.stay_id,s.check_in, s.check_out, p.name AS pet_name, o.name AS owner_name, r.room_number "
            "FROM stays AS s "
            "JOIN pets AS p ON s.pet_id = p.pet_id "
            "JOIN owners AS o ON p.owner_id = o.owner_id "
            "JOIN rooms AS r ON s.room_id = r.room_id "
        )
        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(sql)
                return cursor.fetchall()

    def get_pets(self):
        sql = (
            "SELECT pet_id, name "
            "FROM pets "
        )
        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(sql)
                return cursor.fetchall()

    def get_rooms(self):
        sql = (
            "SELECT room_id, room_number "
            "FROM rooms "
            "ORDER BY CAST(room_number AS UNSIGNED) "
        )
        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(sql)
                return cursor.fetchall()