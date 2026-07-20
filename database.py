import mysql.connector

connection = mysql.connector.connect (
    host = "localhost",
    user = "root",
    password = "2911",
    database = "inventory_system"
)

cursor = connection.cursor()