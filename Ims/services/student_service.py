from database_.db import *
from models.student import *
from datetime import datetime

def valid_name(name):
    return name.strip() != ""

def valid_mobile(mobile):
    return mobile.isdigit() and len(mobile) == 10

def valid_email(email):
    if "@" in email and "." in email:
        return True
    return False

def valid_date(date):
    try:
        datetime.strptime(date,"%Y-%m-%d")
        return True
    except:
        return False

# Add student
def admission_student():
    conn=get_connection()
    cursor=conn.cursor()

    student_name=input("Enter student name: ")

    if not valid_name(student_name):
        print("Invalid name")
        return

    mobile=input("Enter mobile no: ")

    if not valid_mobile(mobile):
        print("Invalid mobile number")
        return

    mobile=int(mobile)
    email=input("Enter email: ")
    if not valid_email(email):
        print("Invalid email")
        return

    address=input("Enter address: ")
    if address.strip()=="":
        print("Address required")
        return

    admission_date=input("Enter admission date yyyy-mm-dd: ")
    if not valid_date(admission_date):
        print("Invalid date")
        return
    
    try:
        batch_id=int(input("Enter batch id: "))
        cource_id=int(input("Enter course id: "))
    except ValueError:
        print("Enter valid integer")
        return

    # duplicate check
    cursor.execute("select * from students where email=%s or mobile=%s",(email,mobile))

    if cursor.fetchone():
        print("Student already exists")
        return

    s=student(student_name,mobile,email,address,admission_date,batch_id,cource_id)

    query="insert into students (student_name,mobile,email,address,admission_date,batch_id,cource_id) values(%s,%s,%s,%s,%s,%s,%s)"
    values=(s.student_name,s.mobile,s.email,s.address,s.admission_date,s.batch_id,s.cource_id)
    cursor.execute(query,values)
    conn.commit()

    print("Student added")
    cursor.close()
    conn.close()

# View
def view_student():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("select * from students")
    rows=cursor.fetchall()
    print("student_id student_name mobile email address admission_date batch_id cource_id")
    print("===============================================================================")
    for row in rows:
        print(row)
        
    cursor.close()
    conn.close()
# Search
def search_student():
    conn=get_connection()
    cursor=conn.cursor()

    try:
        student_id=int(input("Enter Student ID: "))

    except ValueError:
        print("Enter valid number")
        return

    cursor.execute("select * from students where student_id=%s",(student_id,))
    row=cursor.fetchone()
    if row:
        print("student_id student_name mobile email address admission_date batch_id cource_id")
        print("===============================================================================")
        print(row)
    else:
        print("Student not found")
        
    cursor.close()
    conn.close()

# Delete
def delete_student():
    conn=get_connection()
    cursor=conn.cursor()

    try:
        sid=int(input("Enter student id to delete: "))
    except ValueError:
        print("Enter valid number")
        return

    cursor.execute("select * from students where student_id=%s",(sid,))
    if cursor.fetchone() is None:
        print("Student not found")
        return

    cursor.execute("delete from students where student_id=%s", (sid,))
    conn.commit()

    print("Student deleted")
    cursor.close()
    conn.close()

# Update
def update_student_alldetails():
    conn=get_connection()
    cursor=conn.cursor()

    try:
        sid=int(input("Enter student id to update: "))
    except ValueError:
        print("Enter valid number")
        return

    cursor.execute("select * from students where student_id=%s",(sid,))
    row=cursor.fetchone()
    print(row)
    if row is None:
        print("Student not found")
        return
    
    student_name=input("Enter new name: ")
    if not valid_name(student_name):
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

    address=input("Enter address: ")
    admission_date=input("Enter date yyyy-mm-dd: ")
    if not valid_date(admission_date):
        print("Invalid date")
        return

    batch_id=int(input("Enter batch id: "))
    cource_id=int(input("Enter course id: "))

    cursor.execute("update students set student_name=%s,mobile=%s,email=%s,address=%s,admission_date=%s,batch_id=%s,cource_id=%s where student_id=%s",(student_name,mobile,email,address,admission_date,batch_id,cource_id,sid))
    conn.commit()
    print("Updated successfully")

    cursor.close()
    conn.close()

# Change batch
def change_batch():
    conn=get_connection()
    cursor=conn.cursor()

    try:
        student_id=int(input("Enter student id: "))

    except ValueError:
        print("Enter valid number")
        return

    batch_id=int(input("Enter new batch id: "))
    cursor.execute("update students set batch_id=%s where student_id=%s",(batch_id,student_id))

    conn.commit()
    print("Batch changed")
    cursor.close()
    conn.close()

# Show all details
def view_Student_allDetails():
    conn=get_connection()
    cursor=conn.cursor()

    try:
        student_id=int(input("Enter Student ID: "))
    except ValueError:
        print("Enter valid number")
        return
    
    cursor.execute("SELECT s.student_name,c.cource_name,b.batch_name FROM students s JOIN cources c ON s.cource_id=c.cource_id JOIN batches b ON s.batch_id=b.batch_id WHERE s.student_id=%s",(student_id,))
    rows=cursor.fetchone()
    if rows:
        print("student_name cource_name batch_name")
        print("===========================================")
    else:
        print("No record found")
    cursor.close()
    conn.close()