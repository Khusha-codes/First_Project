import mysql.connector

class connection:
    def connect(self):
        conn = mysql.connector.connect(
            host = "localhost",
            port = 3306,
            user = "root",
            password = "khushi",
            database = "hotel"
        )

        return conn