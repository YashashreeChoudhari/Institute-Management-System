from database_.db import *
from services.student_service import *
from services.cource_services import *
from services.batches_services import *
from services.faculty_services import *
from services.attendance_services import *
from services.followup_services import *
from services.fee_services import *
from services.fee_transaction_services import *
from services.certificate_services import *

def faculty_panel():
    while True:
        print("1. Attendance CRUD\n2. Student CRUD\n3. View cource\n4. View batch\n5. Exit")
        choice=int(input("Enter your choice"))
        match choice:
            case 1:
                while True:
                    print("1. Mark Attendance\n2. View Attendance\n3. Search Attendance\n4. Update Attendance\n5. Delete Attendance\n6. View all the details(like student name,batch name)\n7. Exit")
                    choice=int(input("Enter the choice"))
                    match choice:
                        case 1:
                            mark_attendance()
                        case 2:
                            view_attendance()
                        case 3:
                            print("1. Search by ID\n2. Search by Date\n")
                            choice=int(input("enter your choice"))
                            match choice:
                                case 1:
                                    search_byid()
                                case 2:
                                    search_bydate()
                                case _:
                                    print("invalid choice")
                        case 4:
                            update_attendance()
                        case 5:
                            delete_attendance()
                        case 6:
                            print("1. Total present student\n2. Total Absent student\n3. View all the details\n")
                            choice=int(input("enter your choice"))
                            match choice:
                                case 1:
                                    total_present_students()
                                case 2:
                                    total_absent_students()
                                case 3:
                                    view_alldetails_attendance()
                                case _:
                                    print("invalid choice")
                        case 7:
                            print("Exit from ams")
                            break
                        case _:
                            print("Invalid Choice")
            case 2:
                print("1. View student\n2. View all the details\n3. Exit")
                choice=int(input("enter your choice"))
                match choice:
                    case 1:
                        view_student()
                    case 2:
                        view_Student_allDetails()
                    case 3:
                        print("Exit viewing")
                        break
                    case _:
                        print("Invalid Choice")
            case 3:
                view_cource()
            case 4:
                view_batch()
            case 5:
                print("Exit faculty panel")
                break
            case _:
                print("Invalid choice")
                
                
                
            