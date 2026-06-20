from database_.db import *
from models.fee import *

def valid_number(value):
    try:
        return int(value)
    except ValueError:
        return None

def valid_amount(value):
    try:
        amount=int(value)
        return amount >= 0
    except ValueError:
        return False

# Add fee
def add_fee():
    conn=get_connection()
    cursor=conn.cursor()

    student_id=valid_number(input("Enter student id: "))
    if student_id is None:
        print("Enter valid student id")
        return

    total_fee=input("Enter total fees: ")
    if not valid_amount(total_fee):
        print("Invalid total fee")
        return

    paid_amount=input("Enter paid amount: ")
    if not valid_amount(paid_amount):
        print("Invalid paid amount")
        return

    pending_amount=int(total_fee)-int(paid_amount)
    if pending_amount < 0:
        print("Paid amount cannot be greater than total fee")
        return

    # student check
    cursor.execute("select * from students where student_id=%s",(student_id,))
    if cursor.fetchone() is None:
        print("Student not found")
        return

    fs=fee(student_id,int(total_fee),int(paid_amount),pending_amount)

    cursor.execute("insert into fees(student_id,total_fee,paid_amount,pending_amount) values(%s,%s,%s,%s)",(fs.student_id,fs.total_fee,fs.paid_amount,fs.pending_amount))
    conn.commit()
    print("Added fees")

# Update fees
def update_fees_status():
    conn=get_connection()
    cursor=conn.cursor()
    
    student_id=valid_number(input("Enter student id: "))
    if student_id is None:
        print("Invalid id")
        return

    upaid_amount=valid_number(input("Enter amount paid: "))
    if upaid_amount is None:
        print("Invalid amount")
        return

    cursor.execute("select total_fee,paid_amount,pending_amount from fees where student_id=%s",(student_id,))
    row=cursor.fetchone()
    if row is None:
        print("Fee record not found")
        return

    paid_amount=upaid_amount+row[1]

    if paid_amount > row[0]:
        print("Payment exceeds total fee")
        return

    pending_amount=row[0]-paid_amount
    
    cursor.execute("update fees set paid_amount=%s,pending_amount=%s where student_id=%s",(paid_amount,pending_amount,student_id))
    conn.commit()
    print("Fee updated")

# View fee
def view_fee():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("select * from fees")
    rows=cursor.fetchall()
    if rows:
        print("fee_id  student_id  total_fee  paid_amount  pending_amount")
        print("==============================================================")
        for row in rows:
            print(row)
    else:
        print("No fee record found")

# Search fee
def search_fee():
    conn=get_connection()
    cursor=conn.cursor()

    sid=valid_number(input("Enter student id: "))
    if sid is None:
        print("Invalid id")
        return

    cursor.execute("select student_name,total_fee,paid_amount,pending_amount,mode,transaction_id from fees join fees_transactions on fees.fee_id=fees_transactions.fee_id join students on fees.student_id=students.student_id where fees.student_id=%s",(sid,))
    rows=cursor.fetchall()
    if rows:
        print("student_name  total_fee  paid_amount  pending_amount  mode  transaction_id")
        print("========================================================================")
        for row in rows:
            print(row)
    else:
        print("No fee found")

# View pending fee
def view_pendingfee():
    conn=get_connection()
    cursor=conn.cursor()

    sid=valid_number(input("Enter student id: "))
    if sid is None:
        print("Invalid id")
        return
      
    cursor.execute(
    """
    select student_name,pending_amount
    from fees
    join students
    on fees.student_id=students.student_id
    where students.student_id=%s
    """,
    (sid,)
    )
    row=cursor.fetchone()
    if row:
        print("student_name   pending_amount")
        print("============================================")
        print(row)
    else:
        print("No record found")

# Delete fee
def delete_fee():
    conn=get_connection()
    cursor=conn.cursor()

    sid=valid_number(input("Enter student id: "))
    if sid is None:
        print("Invalid id")
        return

    cursor.execute("select * from fees where student_id=%s",(sid,))
    if cursor.fetchone() is None:
        print("Fee record not found")
        return
      
    cursor.execute("delete from fees where student_id=%s",(sid,))
    conn.commit()
    print("Fee deleted")