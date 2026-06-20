from database_.db import *
from models.user import users
from menus.admin_menu import *
from menus.faculty_menu import *
from menus.receptionist_menu import *


class Error(Exception):
    pass


class DuplicateError(Error):
    pass


def add_user():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        username = input("Enter your unique username: ")

        cursor.execute(
            "SELECT username FROM users WHERE username=%s",
            (username,)
        )

        result = cursor.fetchone()

        if result:
            raise DuplicateError("Username already exists!")

        password = input("Enter your password: ")
        role = input("Enter your role (Admin,Faculty,Receptionist) ")

        u = users(username, password, role)

        query = "INSERT INTO users(username,password,role) VALUES(%s,%s,%s)"
        values = (u.username, u.password, u.role)

        cursor.execute(query, values)
        conn.commit()

        print("User added successfully!")

    except DuplicateError as e:
        conn.rollback()
        print("Duplicate Entry!", e)

    except Exception as e:
        conn.rollback()
        print("Something went wrong:", e)



def view_user():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("select * from users")
    rows = cursor.fetchall()

    for row in rows:
        print(row)



def login():
    conn = get_connection()
    cursor = conn.cursor()

    username = input("enter yr username\n")
    password = input("enter yr password\n")
    role = input("enter yr role(Admin,Faculty,Receptionist)\n")

    cursor.execute(
        "select username,password,role from users where username=%s",
        (username,)
    )

    rows = cursor.fetchone()
    if rows and role == rows[2] and username == rows[0] and password == rows[1]:
        print("login success!")

        if role == "Admin":
            admin_panel()

        elif role == "Faculty":
            faculty_panel()

        elif role == "Receptionist":
            receptionist_panel()

        else:
            print("invalid credentials!")

    else:
        print("invalid credentials!")