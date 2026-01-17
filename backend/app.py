from flask import Flask
import mysql.connector
import os
import time

app = Flask(__name__)

def get_db_connection():
    for i in range(5):
        try:
            return mysql.connector.connect(
                host=os.getenv("DB_HOST"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                database=os.getenv("DB_NAME")
            )
        except:
            time.sleep(5)
    return None

@app.route("/")
def home():
    db = get_db_connection()
    if db:
        return "Flask connected to MySQL database!"
    else:
        return "Database connection failed!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
