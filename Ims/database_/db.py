import mysql.connector

def get_connection():
    try:
        conn=mysql.connector.connect(
            host="localhost",
            user="root",
            password="ysh123",
            database="ims")
    except mysql.connector.Error as e:
        print("Database connection failed:", e)
        return None
    return conn

get_connection()
      