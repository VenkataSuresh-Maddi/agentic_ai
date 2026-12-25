import os 
from dotenv import load_dotenv
import mysql.connector


load_dotenv()

db = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = os.getenv("MYSQL_PASSWORD"),
)


cursor = db.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS student")
cursor.execute("use student")


cursor.execute("create table IF NOT EXISTS vvit(name VARCHAR(255),branch VARCHAR(255), age INT, marks INT)")

cursor.execute("insert into vvit values('ramesh','cse',21,87)")
db.commit()

cursor.execute("SELECT * FROM vvit")
print(cursor.fetchall())