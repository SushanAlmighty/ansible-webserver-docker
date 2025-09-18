import os
from flask import Flask
import pymysql

app = Flask(__name__)

# MySQL configuration
mysql_host = os.getenv("MYSQL_DATABASE_HOST", "localhost")
mysql_user = "db_user"
mysql_password = "Passw0rd"
mysql_db = "employee_db"

def get_db_connection():
    return pymysql.connect(
        host=mysql_host,
        user=mysql_user,
        password=mysql_password,
        database=mysql_db
    )

@app.route("/")
def main():
    return "Welcome!"

@app.route("/read_from_database")
def read():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees;")
    rows = cursor.fetchall()
    conn.close()
    return ",".join(str(row[0]) for row in rows)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
