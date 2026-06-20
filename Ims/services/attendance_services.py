from database_.db import *
from models.attendance import attendance
from datetime import datetime


def valid_date(date):
    try:
        datetime.strptime(date,"%Y-%m-%d")
        return True
    except ValueError:
        return False


def valid_status(status):
    return status in ["Present","Absent"]


def valid_id(value):
    try:
        return int(value)
    except ValueError:
        return None



def mark_attendance():
    conn=get_connection()
    cursor=conn.cursor()

    student_id=valid_id(input("Enter student id: "))
    batch_id=valid_id(input("Enter batch id: "))
    if student_id is None or batch_id is None:
        print("Enter valid id")
        return

    attendance_date=input("Enter attendance date (yyyy-mm-dd): ")
    if not valid_date(attendance_date):
        print("Invalid date")
        return

    status=input("Enter attendance status(Present/Absent): ")
    if not valid_status(status):
        print("Invalid status")
        return

    cursor.execute("select * from students where student_id=%s",(student_id,))
    if cursor.fetchone() is None:
        print("Student not found")
        return

    a=attendance(student_id,batch_id,attendance_date,status)
    query="""
    insert into attendance
    (student_id,batch_id,attendance_date,status)
    values(%s,%s,%s,%s)
    """
    values=(a.student_id,a.batch_id,a.attendance_date,a.status)
    cursor.execute(query,values)
    conn.commit()
    print("Attendance marked")



def view_attendance():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("select * from attendance")
    rows=cursor.fetchall()

    if rows:
        print(" attendance_id   student_name   batch_name   attendance_date   status")
        print("=====================================================================")
        for row in rows:
            print(row)
    else:
        print("No attendance found")



def search_byid():
    conn=get_connection()
    cursor=conn.cursor()

    aid=valid_id(input("Enter attendance id: "))
    if aid is None:
        print("Enter valid id")
        return

    cursor.execute("select * from attendance where attendance_id=%s",(aid,))
    row=cursor.fetchone()

    if row:
        print(" attendance_id   student_name   batch_name   attendance_date   status")
        print("=====================================================================")
        print(row)
    else:
        print("Attendance not found")



def search_bydate():
    conn=get_connection()
    cursor=conn.cursor()

    date=input("Enter date yyyy-mm-dd: ")
    if not valid_date(date):
        print("Invalid date")
        return

    status=input("Enter attendance status: ")
    if not valid_status(status):
        print("Invalid status")
        return

    cursor.execute(
    """
    select student_name,batch_name,attendance_date,status
    from attendance
    join students
    on students.student_id=attendance.student_id
    join batches
    on batches.batch_id=attendance.batch_id
    where attendance_date=%s and status=%s
    """,
    (date,status)
    )

    rows=cursor.fetchall()

    if rows:
        print(" student_name   batch_name   attendance_date   status")
        print("==============================================================")
        for row in rows:
            print(row)
    else:
        print("No record found")



def total_present_students():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("select count(*) from attendance where status='Present'")
    row=cursor.fetchone()
    print("Total present students:", row[0])



def total_absent_students():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("select count(*) from attendance where status='Absent'")
    row=cursor.fetchone()
    print("Total absent students:", row[0])

def update_attendance():
    conn=get_connection()
    cursor=conn.cursor()

    aid=valid_id(input("Enter attendance id: "))
    if aid is None:
        print("Invalid id")
        return

    student_id=valid_id(input("Enter new student id: "))
    batch_id=valid_id(input("Enter new batch id: "))
    if student_id is None or batch_id is None:
        print("Invalid id")
        return

    attendance_date=input("Enter new date yyyy-mm-dd: ")
    if not valid_date(attendance_date):
        print("Invalid date")
        return

    status=input("Enter new status: ")
    if not valid_status(status):
        print("Invalid status")
        return

    cursor.execute(
    """
    update attendance set
    student_id=%s,
    batch_id=%s,
    attendance_date=%s,
    status=%s
    where attendance_id=%s
    """,
    (student_id,batch_id,attendance_date,status,aid)
    )

    conn.commit()
    print("Details updated")



def delete_attendance():
    conn=get_connection()
    cursor=conn.cursor()

    aid=valid_id(input("Enter attendance id: "))
    if aid is None:
        print("Invalid id")
        return

    cursor.execute(
        "select * from attendance where attendance_id=%s",
        (aid,)
    )

    if cursor.fetchone() is None:
        print("Attendance not found")
        return

    cursor.execute(
        "delete from attendance where attendance_id=%s",
        (aid,)
    )

    conn.commit()
    print("Data deleted")



def view_alldetails_attendance():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute(
    """
    select student_name,batch_name,attendance_date,status
    from attendance
    join students
    on students.student_id=attendance.student_id
    join batches
    on batches.batch_id=attendance.batch_id
    """
    )

    rows=cursor.fetchall()
    print(" student_name   batch_name   attendance_date   status")
    print("==============================================================")
    for row in rows:
        print(row)



def view_attendance_studentspecific():
    conn=get_connection()
    cursor=conn.cursor()

    sid=valid_id(input("Enter student id: "))
    if sid is None:
        print("Invalid id")
        return

    cursor.execute(
    """
    select student_name,batch_name,attendance_date,status
    from attendance
    join students
    on students.student_id=attendance.student_id
    join batches
    on batches.batch_id=attendance.batch_id
    where attendance.student_id=%s
    """,(sid,))

    row=cursor.fetchone()
    if row:
        print(" student_name   batch_name   attendance_date   status")
        print("==============================================================")
        print(row)
    else:
        print("No attendance found")