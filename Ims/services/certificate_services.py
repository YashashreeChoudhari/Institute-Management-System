from database_.db import *
from models.certificate import *
from datetime import datetime

def valid_date(date):
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def valid_certificate_no(no):
    return no.strip() != ""

def generate_certificate():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        student_id = int(input("Enter student id: "))
    except ValueError:
        print("Enter valid student id")
        return

    issue_date = input("Enter issue date yyyy-mm-dd: ")
    if not valid_date(issue_date):
        print("Invalid date")
        return

    certificate_no = input("Enter certificate no: ")
    if not valid_certificate_no(certificate_no):
        print("Certificate no required")
        return

    cursor.execute(
        "select * from students where student_id=%s",
        (student_id,)
    )

    if cursor.fetchone() is None:
        print("Student not found")
        return

    c = certificate(student_id, issue_date, certificate_no)

    cursor.execute(
        """
        insert into certificates
        (student_id,issue_date,certificate_no)
        values(%s,%s,%s)
        """,
        (
            c.student_id,
            c.issue_date,
            c.certificate_no
        )
    )

    conn.commit()
    print("Added details in certificate")

def update_certificate():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cid = int(input("Enter certificate id: "))
    except ValueError:
        print("Enter valid id")
        return

    cursor.execute(
        "select * from certificates where certificate_id=%s",
        (cid,)
    )

    if cursor.fetchone() is None:
        print("Certificate not found")
        return

    try:
        student_id = int(input("Enter new student id: "))
    except ValueError:
        print("Enter valid student id")
        return

    issue_date = input("Enter new issue date: ")
    if not valid_date(issue_date):
        print("Invalid date")
        return

    certificate_no = input("Enter new certificate no: ")
    if not valid_certificate_no(certificate_no):
        print("Certificate no required")
        return

    cursor.execute(
        """
        update certificates set
        student_id=%s,
        issue_date=%s,
        certificate_no=%s
        where certificate_id=%s
        """,
        (student_id,issue_date,certificate_no, cid))
    conn.commit()
    print("Details updated")


def view_certificate():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        sid = int(input("Enter student id: "))
    except ValueError:
        print("Enter valid id")
        return

    cursor.execute(
        """
        select student_name,duration,cource_name,
        start_date,issue_date,certificate_no,faculty_name
        from certificates
        join students on certificates.student_id=students.student_id
        join cources on cources.cource_id=students.cource_id
        join batches on batches.cource_id=cources.cource_id
        join faculty on faculty.faculty_id=batches.faculty_id
        where certificates.student_id=%s
        """,
        (sid,)
    )

    row = cursor.fetchone()
    if row:
        print(" student_name   duration   cource_name   start_date   issue_date   certificate_no   faculty_name")
        print("==============================================================================================================")
        print(row)
    else:
        print("Certificate not found")



def search_certificate():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        sid = int(input("Enter student id: "))
    except ValueError:
        print("Enter valid id")
        return

    cursor.execute(
        """
        select student_name,certificate_id,issue_date,certificate_no
        from certificates
        join students
        on certificates.student_id=students.student_id
        where certificates.student_id=%s
        """,(sid,))

    row = cursor.fetchone()
    if row:
        print(" student_name   certificate_id   issue_date   certificate_no")
        print("====================================================================")
        print(row)
    else:
        print("No certificate found")


def verify_certificateno():
    conn = get_connection()
    cursor = conn.cursor()

    certificate_no = input("Enter certificate no to verify: ")

    cursor.execute(
        "select certificate_no from certificates where certificate_no=%s",
        (certificate_no,)
    )

    row = cursor.fetchone()
    if row:
        print("Certificate available")
    else:
        print("Not found")
        
def print_certificate():
    conn=get_connection()
    cursor=conn.cursor()
    
    sid=int(input("Enter the student id"))
    cursor.execute("select student_name,duration,cource_name,start_date,issue_date,certificate_no,faculty_name from certificates join students on certificates.student_id=students.student_id join cources on cources.cource_id=students.cource_id join batches on batches.cource_id=cources.cource_id join faculty on faculty.faculty_id=batches.faculty_id where certificates.student_id=%s",(sid,))
    row=cursor.fetchone()
    
    print('''
 _______________________________________________________________________________________________________
                                       LINKCODE TECHNOLOGIES                                           
               ========================================================================                                       
                                                                                                       
                                      CERTIFICATE OF TRAINING                                          
                                                                                                       
           This is to certify that Mr/Ms.''',row[0],'''from Linkcode Technologies Pvt Ltd              
                   has successfully undergone a''',row[1],'''online training on:                       
                                                                                                       
                                           ''',row[2],'''                                              
                                                                                                       
      The training curriculum comprehensively covered all the foundational and advanced modules.       
        It also included Project building which would enhance the core and test the knowledge.         
                                                                                                      
                              The program was conducted from''',row[3],'''.                            
                We wish them the absolute best in their future professional endeavors.                 
                                                                                                       
                                                                                                       
      Date of Issue:''',row[4],'''                           Certificate Serial No:''',row[5],'''      
                                                                                                       
                                                                                                       
            Mr/Ms.''',row[6],'                                              ','''Mr.Rahul Sir               
        Title:Faculty Coordinator                                   Title: Head of Training           
________________________________________________________________________________________________________''')
