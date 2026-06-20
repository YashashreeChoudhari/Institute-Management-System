from database_.db import *
from models.followup import *
from datetime import datetime

def valid_date(date):
    try:
        datetime.strptime(date,"%Y-%m-%d")
        return True
    except ValueError:
        return False

def valid_id(value):
    try:
        return int(value)
    except ValueError:
        return None

def valid_text(value):
    return value.strip()!=""

def add_followup():
    conn=get_connection()
    cursor=conn.cursor()

    student_id=valid_id(input("Enter student id: "))
    if student_id is None:
        print("Invalid student id")
        return

    followup_date=input("Enter followup date yyyy-mm-dd: ")
    if not valid_date(followup_date):
        print("Invalid date")
        return

    reason=input("Enter reason: ")
    if not valid_text(reason):
        print("Reason required")
        return

    next_followup=input("Enter next followup date yyyy-mm-dd: ")
    if not valid_date(next_followup):
        print("Invalid next followup date")
        return

    remarks=input("Enter remarks: ")
    if not valid_text(remarks):
        print("Remarks required")
        return
    
    cursor.execute("select * from students where student_id=%s",(student_id,))
    if cursor.fetchone() is None:
        print("Student not found")
        return

    f=followup(student_id,followup_date,reason,next_followup,remarks)

    cursor.execute("insert into followups (student_id,followup_date,reason,next_followup,remarks) values(%s,%s,%s,%s,%s)",(f.student_id,f.followup_date,f.reason,f.next_followup,f.remarks))
    conn.commit()
    print("Added followup")

def view_followup():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("select * from followups")
    rows=cursor.fetchall()
    if rows:
        print("followup_id  student_id  followup_date  reason  next_followup  remarks")
        print("====================================================================================")
        for row in rows:
            print(row)
    else:
        print("No followup found")

def update_followup():
    conn=get_connection()
    cursor=conn.cursor()

    followup_id=valid_id(input("Enter followup id: "))
    if followup_id is None:
        print("Invalid id")
        return

    cursor.execute("select * from followups where followup_id=%s",(followup_id,))
    if cursor.fetchone() is None:
        print("Followup not found")
        return

    student_id=valid_id(input("Enter new student id: "))
    if student_id is None:
        print("Invalid student id")
        return

    followup_date=input("Enter new date yyyy-mm-dd: ")
    if not valid_date(followup_date):
        print("Invalid date")
        return

    reason=input("Enter new reason: ")

    next_followup=input("Enter next followup date yyyy-mm-dd: ")
    if not valid_date(next_followup):
        print("Invalid date")
        return

    remarks=input("Enter new remarks: ")

    cursor.execute(
    """
    update followups set
    student_id=%s,
    followup_date=%s,
    reason=%s,
    next_followup=%s,
    remarks=%s
    where followup_id=%s
    """,(student_id,followup_date,reason,next_followup,remarks,followup_id))
    
    conn.commit()
    print("Followup details updated")

def delete_followup():
    conn=get_connection()
    cursor=conn.cursor()

    followup_id=valid_id(input("Enter followup id to delete: "))
    if followup_id is None:
        print("Invalid id")
        return

    cursor.execute(
        "select * from followups where followup_id=%s",
        (followup_id,)
    )
    if cursor.fetchone() is None:
        print("Followup not found")
        return

    cursor.execute(
        "delete from followups where followup_id=%s",
        (followup_id,)
    )
    conn.commit()
    print("Followup deleted")

def search_followup_bystudent():
    conn=get_connection()
    cursor=conn.cursor()
    
    sid=valid_id(input("Enter student id: "))
    if sid is None:
        print("Invalid student id")
        return

    cursor.execute(
        "select * from followups where student_id=%s",
        (sid,)
    )
    rows=cursor.fetchone()
    if rows:
        print("followup_id  student_id  followup_date  reason  next_followup  remarks")
        print("=======================================================================")
        for row in rows:
            print(row)
    else:
        print("No followup found")