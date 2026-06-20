from database_.db import *
from models.fee_transaction import *
from datetime import datetime


def valid_amount(amount):
    return amount.isdigit() and int(amount)>0


def valid_date(date):
    try:
        datetime.strptime(date,"%Y-%m-%d")
        return True
    except ValueError:
        return False


def valid_mode(mode):
    return mode in ["Cash","UPI","Card","Bank Transfer"]


def add_feetransaction():
    conn=get_connection()
    cursor=conn.cursor()

    try:
        fee_id=int(input("Enter fee id: "))
    except ValueError:
        print("Enter valid fee id")
        return

    amount=input("Enter amount: ")
    if not valid_amount(amount):
        print("Invalid amount")
        return
    
    amount=int(amount)

    payment_date=input("Enter payment date yyyy-mm-dd: ")
    if not valid_date(payment_date):
        print("Invalid date")
        return


    mode=input("Enter mode (Cash/UPI/Card/Bank Transfer): ")
    if not valid_mode(mode):
        print("Invalid payment mode")
        return

    cursor.execute("select * from fees where fee_id=%s",(fee_id,))
    if cursor.fetchone() is None:
        print("Fee id does not exist")
        return

    t=fee_transaction(fee_id,amount,payment_date,mode)
    cursor.execute(
    "insert into fees_transactions(fee_id,amount,payment_date,mode) values(%s,%s,%s,%s)",(t.fee_id,t.amount,t.payment_date,t.mode))
    conn.commit()
    print("Added fee transaction")
    cursor.close()
    conn.close()


def view_feetransaction():
    conn=get_connection()
    cursor=conn.cursor()

    try:
        fid=int(input("Enter fee id: "))

    except ValueError:
        print("Enter valid fee id")
        return
    
    cursor.execute(
    """
    select student_name,amount,payment_date,mode
    from fees_transactions
    join fees
    on fees_transactions.fee_id=fees.fee_id
    join students
    on fees.student_id=students.student_id
    where fees_transactions.fee_id=%s
    """,
    (fid,)
    )

    row=cursor.fetchone()
    if row:
        print("student_name   amount   payment_date   mode")
        print("============================================")
        print(row)
    else:
        print("No transaction found")
        
    cursor.close()
    conn.close()