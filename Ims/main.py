from database_.db import *
from services.user_services import *
from menus.admin_menu import *
from menus.faculty_menu import *
from menus.receptionist_menu import *


def valid_choice(value):
    try:
        return int(value)
    except ValueError:
        return None
    
while True:

    print("1. Add user\n2. View User\n3. Login\n4. Exit")
    choice = valid_choice(input("Enter choice: "))
    if choice is None:
        print("Please enter a valid number")
        continue
    match choice:
        case 1:
            add_user()
        case 2:
            view_user()
        case 3:
            login()
        case 4:
            print("Exit from IMS")
            break
        case _:
            print("Invalid choice")