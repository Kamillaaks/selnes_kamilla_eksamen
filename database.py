import mysql.connector
from mysql.connector import errorcode

import os
from dotenv import load_dotenv

load_dotenv()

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
    print("det funker")
    cnx.close()