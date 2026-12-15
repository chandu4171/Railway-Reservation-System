
import os
import mysql.connector


class Database:

    def __init__(self):

        self.connection = mysql.connector.connect(
            host=os.getenv("RAILWAY_DB_HOST", "127.0.0.1"),
            port=int(os.getenv("RAILWAY_DB_PORT", "3306")),
            user=os.getenv("RAILWAY_DB_USER", "root"),
            password=os.getenv("RAILWAY_DB_PASSWORD"),
            database=os.getenv("RAILWAY_DB_NAME", "railway_reservation"),
            ssl_ca=os.path.join(os.path.dirname(__file__), "ca.pem"),
            ssl_verify_cert=True,
            connection_timeout=10
        )

        self.cursor = self.connection.cursor()

        print("Database connected successfully!")
