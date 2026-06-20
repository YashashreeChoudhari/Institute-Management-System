from database_.db import *
from models.cource import cource


def valid_name(name):
    return name.strip() != ""

def valid_number(value):
    try:
        return int(value)
    except ValueError:
        return None

def add_cource():
    conn=get_connection()
    cursor=conn.cursor()

    cource_name=input("Enter course name: ")
    if not valid_name(cource_name):
        print("Invalid course name")
        return

    duration=valid_number(input("Enter course duration: "))
    if duration is None:
        print("Enter valid duration")
        return

    fees=valid_number(input("Enter course fees: "))
    if fees is None:
        print("Enter valid fees")
        return

    c=cource(cource_name,duration,fees)
    cursor.execute(
    """
    insert into cources(cource_name,duration,fees)
    values(%s,%s,%s)
    """,(c.cource_name,c.duration,c.fees))

    conn.commit()
    print("Course added")

    cursor.close()
    conn.close()



def update_cource_Byname():
    conn=get_connection()
    cursor=conn.cursor()

    cid=valid_number(input("Enter course id: "))
    if cid is None:
        print("Invalid id")
        return

    cursor.execute("select * from cources where cource_id=%s",(cid,))
    if cursor.fetchone() is None:
        print("No course found")
        return

    cource_name=input("Enter new course name: ")
    if not valid_name(cource_name):
        print("Invalid name")
        return

    cursor.execute("update cources set cource_name=%s where cource_id=%s",(cource_name,cid))
    conn.commit()
    print("Updated name")



def update_cource_Byduration():
    conn=get_connection()
    cursor=conn.cursor()

    cid=valid_number(input("Enter course id: "))
    if cid is None:
        print("Invalid id")
        return

    duration=valid_number(input("Enter new duration: "))
    if duration is None:
        print("Invalid duration")
        return

    cursor.execute(
        "update cources set duration=%s where cource_id=%s",
        (duration,cid)
    )
    conn.commit()
    print("Updated duration")

def update_cource_Byfees():
    conn=get_connection()
    cursor=conn.cursor()
    cid=valid_number(input("Enter course id: "))
    if cid is None:
        print("Invalid id")
        return

    fees=valid_number(input("Enter new fees: "))
    if fees is None:
        print("Invalid fees")
        return

    cursor.execute("update cources set fees=%s where cource_id=%s",(fees,cid))
    conn.commit()
    print("Updated fees")

def update_cource_alldetails():
    conn=get_connection()
    cursor=conn.cursor()

    cid=valid_number(input("Enter course id: "))
    if cid is None:
        print("Invalid id")
        return

    cource_name=input("Enter new course name: ")
    duration=valid_number(input("Enter new duration: "))
    fees=valid_number(input("Enter new fees: "))
    if not valid_name(cource_name):
        print("Invalid name")
        return

    if duration is None or fees is None:
        print("Invalid number")
        return

    cursor.execute(
    """
    update cources set
    cource_name=%s,
    duration=%s,
    fees=%s
    where cource_id=%s
    """,
    (cource_name,duration,fees,cid)
    )

    conn.commit()
    print("Updated all details")


def delete_cource():
    conn=get_connection()
    cursor=conn.cursor()

    cid=valid_number(input("Enter course id to delete: "))
    if cid is None:
        print("Invalid id")
        return

    cursor.execute(
        "select * from cources where cource_id=%s",
        (cid,)
    )

    if cursor.fetchone() is None:
        print("Course not found")
        return

    cursor.execute("delete from cources where cource_id=%s",(cid,))
    conn.commit()
    print("Course deleted")


def view_cource():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("select * from cources")
    rows=cursor.fetchall()
    if rows:
        print("course_id  course_name  duration  fees")
        print("============================================")
        for row in rows:
            print(row)
    else:
        print("No course found")

def search_byid():
    conn=get_connection()
    cursor=conn.cursor()

    cid=valid_number(input("Enter course id: "))
    if cid is None:
        print("Invalid id")
        return

    cursor.execute("select * from cources where cource_id=%s",(cid,))
    row=cursor.fetchone()
    if row:
        print("course_id  course_name  duration  fees")
        print("============================================")
        print(row)
    else:
        print("No course found")


def search_byname():
    conn=get_connection()
    cursor=conn.cursor()

    cource_name=input("Enter course name: ")
    cursor.execute("select * from cources where cource_name=%s",(cource_name,))

    row=cursor.fetchone()
    if row:
        print("course_id  course_name  duration  fees")
        print("============================================")
        print(row)
    else:
        print("No course found")


def view_cource_studentspecific():
    conn=get_connection()
    cursor=conn.cursor()

    cid=valid_number(input("Enter course id: "))
    if cid is None:
        print("Invalid id")
        return

    cursor.execute(
        "select * from cources where cource_id=%s",
        (cid,)
    )

    row=cursor.fetchone()
    if row:
        print("course_id  course_name  duration  fees")
        print("============================================")
        print(row)
    else:
        print("No course found")