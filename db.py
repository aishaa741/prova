import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="pythonuser",
  password="password123",
  database="Gatti"
)

mycursor = mydb.cursor()

