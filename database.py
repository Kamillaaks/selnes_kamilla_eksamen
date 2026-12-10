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
            raise
        else:
            return cnx


    def get_stays(self):
        sql = (
            "SELECT s.stay_id, s.check_in, s.check_out, p.name AS pet_name, o.name AS owner_name, r.room_number "
            "FROM stays AS s "
            "JOIN pets AS p ON s.pet_id = p.pet_id "
            "JOIN owners AS o ON p.owner_id = o.owner_id "
            "JOIN rooms AS r ON s.room_id = r.room_id "
            "ORDER BY s.check_in DESC "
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


    def check_room_availability(self, room_id, check_in, check_out, stay_id=None):
        params = {
            "room_id": room_id,
            "check_in": check_in,
            "check_out": check_out,
        }

        if stay_id is None:
            sql = """
                SELECT room_id, check_in, check_out
                FROM stays
                WHERE room_id = %(room_id)s
                    AND check_in < %(check_out)s
                    AND check_out > %(check_in)s
            """
        else:
            sql = """
                SELECT room_id, check_in, check_out
                FROM stays
                WHERE room_id = %(room_id)s
                    AND check_in < %(check_out)s
                    AND check_out > %(check_in)s
                    AND stay_id != %(stay_id)s
            """
            params["stay_id"] = stay_id

        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(sql, params)
                return cursor.fetchall()


    def insert_stay(self, pet_id, room_id, check_in, check_out):
        sql = (
            "INSERT INTO stays "
            "(pet_id, room_id, check_in, check_out) "
            "VALUES (%(pet_id)s, %(room_id)s, %(check_in)s, %(check_out)s) "
        )

        params = {
            "pet_id": pet_id,
            "room_id": room_id,
            "check_in": check_in,
            "check_out": check_out,
        }

        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(sql, params)
                connection.commit()


    def get_stay(self, stay_id):
        sql = (
            "SELECT stay_id, pet_id, room_id, check_in, check_out "
            "FROM stays "
            "WHERE stay_id = %(stay_id)s "
        )

        params = {
            "stay_id": stay_id,
        }

        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(sql, params)
                return cursor.fetchone()


    def update_stay(self, stay_id, pet_id, room_id, check_in, check_out):
        sql = (
            "UPDATE stays "
            "SET pet_id = %(pet_id)s, room_id = %(room_id)s, check_in = %(check_in)s, check_out = %(check_out)s "
            "WHERE stay_id = %(stay_id)s "
        )

        params = {
            "stay_id": stay_id,
            "pet_id": pet_id,
            "room_id": room_id,
            "check_in": check_in,
            "check_out": check_out,
        }

        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(sql, params)
                connection.commit()


    def delete_stay(self, stay_id):
        sql = (
            "DELETE FROM stays "
            "WHERE stay_id = %(stay_id)s "
        )

        params = {
            "stay_id": stay_id
        }

        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(sql, params)
                connection.commit()

