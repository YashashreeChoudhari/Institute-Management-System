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

def admin_panel():
    while True:
        print("1. Student CRUD\n2. Course CRUD \n3. Batch CRUD \n4. Faculty CRUD\n5. Attendance CRUD\n6. Followup CRUD\n7. Fee CRUD\n8. Fees transaction CRUD\n9. Certificate CRUD\n10. Report\n11. Exit")
        choice=int(input("Enter your choice"))
        match choice:
            case 1:
                while True:
                    print("1. Admission of student \n2. Search student \n3. Delete student \n4. View student\n5. Update all the details\n6. Change Batch\n7. View Batch\n8. Exit")
                    choice=int(input("enter your choice"))
                    match choice:
                        case 1:
                            admission_student()
                        case 2:
                            search_student()
                        case 3:
                            delete_student()
                        case 4:
                            view_student()
                        case 5:
                            update_student_alldetails()
                        case 6:
                            change_batch()
                        case 7:
                            view_Student_allDetails()
                        case 8:
                            print("Exit from SMS")
                            break
                        case _ :
                            print("invalid choice")
         
            case 2: 
                while True:
                    print("1. Add course\n2. Update cource \n3. Delete course\n4. View all course\n5.Search cource\n6. Exit")   
                    choice=int(input("enter your choice"))
                    match choice:
                        case 1:
                            add_cource()
                        case 2:
                            print("1. Update by name \n2. Update by duration \n3. Update by fees \n4.Update all details")
                            choice=int(input("enter your choice"))
                            match choice:
                                case 1:
                                    update_cource_Byname()
                                case 2:
                                    update_cource_Byduration()
                                case 3:
                                    update_cource_Byfees()
                                case 4:
                                    update_cource_alldetails()
                                case _:
                                    print("Invalid choice")
                        case 3:
                            delete_cource()
                        case 4:
                            view_cource()
                        case 5:
                            print("1. Search by ID\n2. Search by name")
                            choice=int(input("enter your choice"))
                            match choice:
                                case 1:
                                    search_byid()
                                case 2:
                                    search_byname()
                                case _:
                                    print("invalid choice")
                        case 6:
                            print("Exit from course")
                            break
                        case _ :
                            print("invalid choice")     
        
            case 3:
                while True:
                    print("1. Add batch \n2. Update batch \n3. Delete batch\n4. View batch \n5. Search batch\n6. Assign Faculty\n7.Remove Faculty\n8. Exit")   
                    choice=int(input("enter your choice"))
                    match choice:
                        case 1:
                            add_batch()
                        case 2:
                            print("1. Update by batch name \n2. Update by duration \n3. Update by fees \n4. Update all details")
                            choice=int(input("enter your choice"))
                            match choice:
                                case 1:
                                    update_batch_Byname()
                                case 2:
                                    update_batch_Bytiming()
                                case 3:
                                    update_batch_Bystartdate()
                                case 4:
                                    update_batch_alldetails()
                                case _:
                                    print("invalid choice")
                        case 3:
                            delete_batch()
                        case 4:
                            view_batch()
                        case 5:
                            search_batch()
                        case 6:
                            assign_faculty()
                        case 7:
                            remove_faculty()
                        case 8:
                            print("exit from BMS")
                            break
                        case _ :
                            print("invalid choice")        
            case 4:
                while True:
                    print("1. Add faculty \n2. Update faculty \n3. Delete faculty\n4. View faculty \n5. Search faculty \n6. Assign batch \n7.View faculty batches\n8.Exit")   
                    choice=int(input("enter your choice"))
                    match choice:
                        case 1:
                            add_faculty()
                        case 2:
                            update_facultyDetails()
                        case 3:
                            delete_faculty()
                        case 4:
                            view_faculty()
                        case 5:
                            print("1. Search by ID\n2. Search by name\n")
                            choice=int(input("enter your choice"))
                            match choice:
                                case 1:
                                 search_faculty_byid()
                                case 2:
                                    search_faculty_byname()
                                case _:
                                    print("invalid choice")
                        case 6:
                            assign_batch()        
                        case 7:
                            view_faculty_batches()
                        case 8:
                            print("exit from fms")
                            break
                    
                        case _ :
                            print("Invalid choice")
                
            case 5:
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
                            print("1. Total presnt student\n2. Total Absent student\n3. View all the details\n")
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
            case 6:
                while True:
                    print("1. Mark followup\n2. View followup\n3. Search followup\n4. Update followup\n5. Delete followup\n6. Exit")
                    choice=int(input("Enter the choice"))
                    match choice:
                        case 1:
                            add_followup()
                        case 2:
                            view_followup()
                        case 3:
                            search_followup_bystudent()
                        case 4:
                            update_followup()
                        case 5:
                            delete_followup()
                        case 6:
                            print("Exit followup system")
                            break
                        case _:
                            print("Invalid choice")
        
            case 7:
                while True:
                    print("1. Add fee\n2. View fee\n3. Search fee\n4. Update fee status\n5. Delete fee\n6. Exit")
                    choice=int(input("Enter the choice"))
                    match choice:
                        case 1:
                            add_fee()
                        case 2:
                            print("1. View whole fee data\n2. View pending fees\n3.Exit")
                            choice=int(input("enter your choice"))
                            match choice:
                                case 1:
                                    view_fee()
                                case 2:
                                    view_pendingfee()
                                case _:
                                    print("Invalid choice")
                            view_fee()
                        case 3:
                            search_fee()
                        case 4:
                            update_fees_status()
                        case 5:
                            delete_fee()
                        case 6:
                            print("Exit fee system")
                            break
                        case _:
                            print("Invalid choice")
                        
        
            case 8:
                while True:
                    print("1. Add transation\n2. View transation\n3. Exit")
                    choice=int(input("Enter the choice"))
                    match choice:
                        case 1:
                            add_feetransaction()
                        case 2:
                            view_feetransaction()
                        case 3:
                            print("Exit fee transation system")
                            break
                        case _:
                            print("Invalid choice")
        
            case 9:
                while True:
                    print("1. Add certificate\n2. View certificate\n3. Search fcertificate\n4. Verify certificate no.\n5. Update certificate(student_id,issue_date,certificate_no)\n6. Print certificate\n7. Exit")
                    choice=int(input("Enter the choice"))
                    match choice:
                        case 1:
                            generate_certificate()
                        case 2:
                            view_certificate()
                            pass
                        case 3:
                            search_certificate()
                        case 4:
                            verify_certificateno()
                        case 5:
                            update_certificate()
                        case 6:
                            print_certificate()
                        case 7:
                            print("Exit Certificate system")
                            break
                        case _:
                            print("Invalid choice")                
                
            case 10:
                while True:
                    print("1. Report of student \n2. Report batch \n3. Report faculty \n4. Report cource\n5. Report attendance\n6. Report fee\n7. Report followup\n8. Exit")
                    choice=int(input("enter your choice"))
                    match choice:
                        case 1:
                            view_student()
                        case 2:
                            view_batch()
                        case 3:
                            view_faculty()
                        case 4:
                            view_cource()
                        case 5:
                            view_attendance()
                        case 6:
                            view_fee()
                        case 7:
                            view_followup()
                        case 8:
                            print("Exit from report")
                            break
                        case _ :
                            print("invalid choice")
            case 11:
                print("Exit from Admin panel")
                break
        
            case _:
                print("invalid choice")
        
        
        