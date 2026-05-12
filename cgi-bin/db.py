import mysql.connector

def get_connection():
	return mysql.connector.connect(
		host="localhost",
		user="UNIQUE_USERNAME",
		password="UNIQUE_PASSWORD",
		database="YOUR_DATABASE"
	)
