import json

class Students:
    # ********* load or create the json file if it not exists ********************
    record = []
    file_name = 'students_records.json'

    def __init__(self):
        self.load_records()
    
    def load_records(self):
        try:
            with open(self.file_name,'r') as file:
                Students.record = json.load(file) 
        except (FileNotFoundError, json.JSONDecodeError):
            Students.record = []
            with open(self.file_name, "w") as file:
                json.dump([], file)

    # ************* student record creation function ***********************(1)

    def student_add(self, name, roll, email, department):

        if not name.replace(" ", "").isalpha():
            print('Name must contain only letters')
            return

        if not roll.isdigit():
            print('Roll must contain only numbers')
            return

        if '@' not in email or '.' not in email:
            print('Invalid email')
            return
        
        for student in Students.record:
            if student["roll"] == int(roll):
                print("Duplicate roll number not allowed")
                return
        
        for student in Students.record:
            if student["email"] == email:
                print("Email already exists")
                return

        student_data = {
            "name": name.title(),
            "roll": int(roll),
            "email": email,
            "department": department.upper()
        }

        Students.record.append(student_data)

        with open(self.file_name, "w") as file:
            json.dump(Students.record, file, indent=4)

        print("Student added successfully!")


# ************* Display all students record ***********************(2)

    def student_show(self):
        if not Students.record:
            print('No Data found in student record. Please create first')
        else:
            i = 1
            print('===== All Students =====')
            for student in Students.record:
                print (f'{i}. Name : {student["name"]}')
                print (f'Roll : {student["roll"]}')
                print (f'Email : {student["email"]}')
                print (f'Department : {student["department"]}\n')
                i +=1
            print('============================\n')


# ********** student record search function including partial search **************************** (3)

    def search_student(self, query):
        query = query.strip()

        if not query:
            print("Search value cannot be empty")
            return

        # Case 1: Roll number
        if query.isdigit():
            roll = int(query)
            for student in Students.record:
                if student["roll"] == roll:
                    print("=== Search Results ===")
                    print (f'Name : {student["name"]}')
                    print (f'Roll : {student["roll"]}')
                    print (f'Email : {student["email"]}')
                    print (f'Department : {student["department"]}\n')
                    return
            print("No student found with this roll")
            return

        # Case 2: Email
        if "@" in query:
            query = query.lower()
            for student in Students.record:
                if student["email"].lower() == query:
                    print("=== Search Results ===")
                    print (f'Name : {student["name"]}')
                    print (f'Roll : {student["roll"]}')
                    print (f'Email : {student["email"]}')
                    print (f'Department : {student["department"]}\n')
                    return
            print("No student found with this email")
            return

        # Case 3: Name (partial match)
        query = query.lower().strip()
        results = []

        for student in Students.record:
            if query in student["name"].lower():
                results.append(student)

        if not results:
            print("No student found with this name")
            return

        print("=== Search Results ===")
        for i, student in enumerate(results, start=1):
            print(f"{i}. Name : {student['name']}")
            print(f"   Roll : {student['roll']}")
            print(f"   Email : {student['email']}")
            print(f"   Department : {student['department']}\n")

    # ***************** Student record remove function ******************* (4)

    def student_remove(self, roll):
        roll = int(roll)

        for student in Students.record:
            if student["roll"] == roll:
                take_consent= input(f'Do you really like to remove Roll: {roll},type:-(y/n): ')
                if take_consent == 'y':
                    Students.record.remove(student)

                    with open(self.file_name, "w") as file:
                        json.dump(Students.record, file, indent=4)

                    print("Student removed successfully")
                    return
                elif take_consent == 'n':
                    print('Okay. I am taking back you to main menu')
                    return
                    
        print("Roll number not found")

    



