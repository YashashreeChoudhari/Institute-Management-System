from database_.db import *
from models.batches import batches
from datetime import datetime

def valid_date(date):
    try:
        datetime.strptime(date,"%Y-%m-%d")
        return True
    except ValueError:
        return False

def valid_timing(timing):
    return timing in ["M","A","E"]

def valid_name(name):
    return name.strip() != ""

def valid_id(value):
    try:
        return int(value)
    except ValueError:
        return None

# Add batch
def add_batch():
    conn=get_connection()
    cursor=conn.cursor()

    batch_name=input("Enter batch name: ")
    if not valid_name(batch_name):
        print("Invalid batch name")
        return

    timing=input("Enter batch timing(M/A/E): ")
    if not valid_timing(timing):
        print("Timing should be M/A/E")
        return

    start_date=input("Enter start date yyyy-mm-dd: ")
    if not valid_date(start_date):
        print("Invalid date")
        return

    cource_id=valid_id(input("Enter course id: "))
    if cource_id is None:
        print("Enter valid course id")
        return
    
    b=batches(batch_name,timing,start_date,cource_id)

    cursor.execute("insert into batches (batch_name,timing,start_date,cource_id) values(%s,%s,%s,%s)",(b.batch_name,b.timing,b.start_date,b.cource_id))
    conn.commit()
    print("Batch added")
    cursor.close()
    conn.close()

# Delete batch
def delete_batch():
    conn=get_connection()
    cursor=conn.cursor()

    bid=valid_id(input("Enter batch id to delete: "))
    if bid is None:
        print("Enter valid id")
        return
    
    cursor.execute("select * from batches where batch_id=%s",(bid,))
    if cursor.fetchone() is None:
        print("Batch not found")
        return

    cursor.execute("delete from batches where batch_id=%s",(bid,))
    conn.commit()
    print("Batch deleted")

    cursor.close()
    conn.close()

# View batch
def view_batch():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("select * from batches")
    rows=cursor.fetchall()
    if rows:
        print("batch_id  batch_name  timing  start_date  cource_id faculty_id")
        print("==================================================")
        for row in rows:
            print(row)
    else:
        print("No batch found")

    cursor.close()
    conn.close()

# Update name
def update_batch_Byname():
    conn=get_connection()
    cursor=conn.cursor()

    bid=valid_id(input("Enter batch id: "))
    if bid is None:
        print("Invalid id")
        return
    
    cursor.execute("select * from batches where batch_id=%s",(bid,))
    if cursor.fetchone() is None:
        print("Batch not found")
        return

    batch_name=input("Enter new batch name: ")
    if not valid_name(batch_name):
        print("Invalid name")
        return

    cursor.execute("update batches set batch_name=%s where batch_id=%s",(batch_name,bid))
    conn.commit()
    print("Updated name")

# Update timing
def update_batch_Bytiming():
    conn=get_connection()
    cursor=conn.cursor()

    bid=valid_id(input("Enter batch id: "))
    if bid is None:
        print("Invalid id")
        return

    timing=input("Enter new timing(M/A/E): ")
    if not valid_timing(timing):
        print("Invalid timing")
        return

    cursor.execute("update batches set timing=%s where batch_id=%s",(timing,bid))
    conn.commit()
    print("Updated timing")

# Update start date
def update_batch_Bystartdate():
    conn=get_connection()
    cursor=conn.cursor()

    bid=valid_id(input("Enter batch id: "))
    if bid is None:
        print("Invalid id")
        return

    start_date=input("Enter new start date yyyy-mm-dd: ")
    if not valid_date(start_date):
        print("Invalid date")
        return

    cursor.execute("update batches set start_date=%s where batch_id=%s",(start_date,bid,))
    conn.commit()
    print("Updated start date")

# Update all details
def update_batch_alldetails():
    conn=get_connection()
    cursor=conn.cursor()

    bid=valid_id(input("Enter batch id: "))
    if bid is None:
        print("Invalid id")
        return

    batch_name=input("Enter new batch name: ")
    timing=input("Enter new timing(M/A/E): ")
    start_date=input("Enter new start date: ")
    cource_id=valid_id(input("Enter new course id: "))


    if not valid_name(batch_name):
        print("Invalid name")
        return

    if not valid_timing(timing):
        print("Invalid timing")
        return

    if not valid_date(start_date):
        print("Invalid date")
        return

    if cource_id is None:
        print("Invalid course id")
        return

    cursor.execute("update batches set batch_name=%s,timing=%s,start_date=%s,cource_id=%s where batch_id=%s",(batch_name,timing,start_date,cource_id,bid ))
    conn.commit()
    print("Updated all details")

# Search batch
def search_batch():
    conn=get_connection()
    cursor=conn.cursor()

    bid=valid_id(input("Enter batch id: "))
    if bid is None:
        print("Invalid id")
        return

    cursor.execute("select * from batches where batch_id=%s",(bid,))
    row=cursor.fetchone()
    if row:
        print("batch_id  batch_name  timing  start_date  cource_id faculty_id")
        print("==================================================")
        print(row)
    else:
        print("No batch found")

# Assign faculty
def assign_faculty():
    conn=get_connection()
    cursor=conn.cursor()

    bid=valid_id(input("Enter batch id: "))
    faculty_id=valid_id(input("Enter faculty id: "))

    if bid is None or faculty_id is None:
        print("Invalid id")
        return

    cursor.execute("update batches set faculty_id=%s where batch_id=%s",(faculty_id,bid))
    conn.commit()
    print("Faculty assigned")

# Remove faculty
def remove_faculty():
    conn=get_connection()
    cursor=conn.cursor()

    bid=valid_id(input("Enter batch id: "))
    if bid is None:
        print("Invalid id")
        return

    cursor.execute("update batches set faculty_id=NULL where batch_id=%s",(bid,))
    conn.commit()
    print("Faculty removed")

# View batch specific
def view_batch_studentspecific():
    conn=get_connection()
    cursor=conn.cursor()

    bid=valid_id(input("Enter batch id: "))
    if bid is None:
        print("Invalid id")
        return

    cursor.execute(
        "select * from batches where batch_id=%s",
        (bid,)
    )


    row=cursor.fetchone()
    if row:
        print("batch_id  batch_name  timing  start_date  cource_id faculty_id")
        print("==================================================")
        print(row)

    else:
        print("No batch found")