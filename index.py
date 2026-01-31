from greeting import greetings,goodbye
from related_function import Students

# show greetings when user run the programme

print(greetings())

# Display menu 

while True:
    print('=========== MENU ===========')
    print('1. Add Student')
    print('2. View Students')
    print('3. Search Student')
    print('4. Remove Student')
    print('5. Exit')
    print('======================\n')

    user_choice = input('Enter Your Choice: ')

    if user_choice == '5':
        print(goodbye())
        break

    elif user_choice == '1':
       name = input('Enter Student Name:')
       roll = input('Enter Roll Number:')
       email = input('Enter Email:')
       department = input('Enter Department:')

       if not name or not roll or not email or not department:
         print('Empty input not allowed')
        
       else:
            record_create = Students()
            record_create.student_add(name,roll,email,department)

    elif user_choice == '2':
        record_show = Students()
        record_show.student_show()

    elif user_choice == '3':
        query = input('Enter students name/email/roll : ')
        record_search = Students()
        record_search.search_student(query)

    elif user_choice == '4':
        roll = input("Enter student Roll Number:\n ")
        record_delete = Students()
        record_delete.student_remove(roll)
    



    
    
