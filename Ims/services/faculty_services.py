from database_.db import *
from models.faculty import *
from models.batches import *
from datetime import datetime

def valid_name(name):
    return name.strip()!=""

def valid_mobile(mobile):
    return mobile.isdigit() and len(mobile)==10

def valid_email(email):
    return "@" in email and "." in email

def valid_date(date):
    try:
        datetime.strptime(date,"%Y-%m-%d")
        return True
    except ValueError:
        return False

def add_faculty():
    conn=get_connection()
    cursor=conn.cursor()

    faculty_name=input("Enter faculty name: ")
    if not valid_name(faculty_name):
        print("Invalid faculty name")
        return

    mobile=input("Enter faculty mobile number: ")

    if not valid_mobile(mobile):
        print("Invalid mobile number")
        return

    mobile=int(mobile)

    email=input("Enter email: ")
    if not valid_email(email):
        print("Invalid email")
        return

    skill=input("Enter skill: ")
    if skill.strip()=="":
        print("Skill required")
        return

    joining_date=input("Enter joining date yyyy-mm-dd: ")
    if not valid_date(joining_date):
        print("Invalid date")
        return

    f=faculty(
        faculty_name,
        mobile,
        email,
        skill,
        joining_date
    )


    cursor.execute(
    """
    insert into faculty
    (faculty_name,mobile,email,skill,joining_date)
    values(%s,%s,%s,%s,%s)
    """,
    (
    f.faculty_name,
    f.mobile,
    f.email,
    f.skill,
    f.joining_date
    ))

    conn.commit()
    print("Faculty added")
    cursor.close()
    conn.close()



def assign_batch():
    conn=get_connection()
    cursor=conn.cursor()

    try:
        faculty_id=int(input("Enter faculty id: "))
        batch_id=int(input("Enter batch id: "))

    except ValueError:
        print("Enter valid number")
        return

    cursor.execute("select * from faculty where faculty_id=%s", (faculty_id,))
    if cursor.fetchone() is None:
        print("Faculty not found")
        return

    cursor.execute("select * from batches where batch_id=%s",(batch_id,))
    if cursor.fetchone() is None:
        print("Batch not found")
        return

    cursor.execute(
    "UPDATE batches SET faculty_id=%s WHERE batch_id=%s",
    (faculty_id,batch_id)
    )
    conn.commit()
    print("Batch assigned successfully")



def view_faculty():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("select * from faculty")
    rows=cursor.fetchall()

    if rows:
        print("faculty_id  faculty_name  mobile email  skill  joining_date")
        print("==============================================================")
        for row in rows:
            print(row)
    else:
        print("No faculty found")


def delete_faculty():
    conn=get_connection()
    cursor=conn.cursor()

    try:
        faculty_id=int(input("Enter faculty id to delete: "))

    except ValueError:
        print("Enter valid number")
        return

    cursor.execute("select * from faculty where faculty_id=%s",(faculty_id,))
    if cursor.fetchone() is None:
        print("Faculty not found")
        return

    cursor.execute("delete from faculty where faculty_id=%s",(faculty_id,))
    conn.commit()
    print("Faculty deleted")


def update_facultyDetails():
    conn=get_connection()
    cursor=conn.cursor()

    try:
        faculty_id=int(input("Enter faculty id: "))

    except ValueError:
        print("Enter valid number")
        return

    cursor.execute("select * from faculty where faculty_id=%s",(faculty_id,))
    if cursor.fetchone() is None:
        print("Faculty not found")
        return

    faculty_name=input("Enter new name: ")
    if not valid_name(faculty_name):
        print("Invalid name")
        return

    mobile=input("Enter new mobile: ")
    if not valid_mobile(mobile):
        print("Invalid mobile")
        return

    mobile=int(mobile)

    email=input("Enter new email: ")
    if not valid_email(email):
        print("Invalid email")
        return

    skill=input("Enter new skill: ")
    
    joining_date=input("Enter new joining date: ")
    if not valid_date(joining_date):
        print("Invalid date")
        return

    cursor.execute(
    """
    update faculty set
    faculty_name=%s,
    mobile=%s,
    email=%s,
    skill=%s,
    joining_date=%s
    where faculty_id=%s
    """,
    (
    faculty_name,
    mobile,
    email,
    skill,
    joining_date,
    faculty_id
    ))

    conn.commit()

    print("Faculty details updated")

def search_faculty_byid():
    conn=get_connection()
    cursor=conn.cursor()

    try:
        faculty_id=int(input("Enter faculty id: "))
    except ValueError:
        print("Enter valid number")
        return

    cursor.execute(
    "select * from faculty where faculty_id=%s",
    (faculty_id,)
    )

    row=cursor.fetchone()
    if row:
        print("faculty_id  faculty_name  mobile email  skill  joining_date")
        print("==============================================================")
        print(row)
    else:
        print("No faculty found")



def search_faculty_byname():
    conn=get_connection()
    cursor=conn.cursor()

    faculty_name=input("Enter faculty name: ")

    cursor.execute(
    "select * from faculty where faculty_name=%s",
    (faculty_name,)
    )
    row=cursor.fetchone()
    if row:
        print("faculty_id  faculty_name  mobile email  skill  joining_date")
        print("==============================================================")
        print(row)
    else:
        print("No faculty found")


def view_faculty_batches():
    conn=get_connection()
    cursor=conn.cursor()

    try:
        fid=int(input("Enter faculty id: "))
    except ValueError:
        print("Enter valid number")
        return

    cursor.execute("select * from batches where faculty_id=%s",(fid,))
    rows=cursor.fetchall()
    if rows:
        print("faculty_id  faculty_name  mobile email  skill  joining_date")
        print("==============================================================")
        for row in rows:
            print(row)
    else:
        print("No batch assigned")