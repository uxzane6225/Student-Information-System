'''
Project: Student Information System
Name: Mendoza, Uriel Laurence M. & Llena, Jack Robert J.
Course & Year: Bachelor of Science in Information Technology
Subject: ITCP 105 - Computer Programming 1 (Fundamentals of Programming)
'''

while True:
    student_id = []
    try:
        with open("students.txt", "r") as f:
            for line in f:
                data = line.strip().split("|")
                data[0] = int(data[0])
                student_id.append(data[0])
    except Exception as e:
        print(f"Error: {e}")

    def student_info():
        global fname, mname, lname, course, year
        fname = input("First name: ")
        mname = input("Middle name: ")
        lname = input("Last name: ")
        course = input("Course: ")
        year = input("Year: ")

    def write():
        f.write(f"{sid}|{lname}, {fname} {mname}.|{course}|{year}\n")
    
    print("="*30)
    print("| Student Information System |")
    print("="*30)
    print("| 1. Add New Student Record  |")
    print("| 2. View all Student Record |")
    print("| 3. Update Student Record   |")
    print("| 4. Delete Student Record   |")
    print("| 5. Exit                    |")
    print("-"*30)
    choice = input("Enter: ")
    match choice:
        case "1":
                sid = 2025000
                for id in student_id:
                    if id >= sid:
                        sid = id + 1
                print("="*35)
                print("|    Enter Student Information    |")
                print("="*35)
                student_info()

                if fname == "" or mname == "" or lname == "" or course == "" or year == "": # Can't be blank
                    print("Please fill in all student data!")
                elif not year.isdigit() or len(year) > 1:  # needs to be 1 DIGIT only
                    print("Year must be a single digit!")
                else:
                    try:
                        with open("students.txt", "a") as f:
                            write()
                    except Exception as e:
                        print(f"Error: {e}")
        case "2":
            print("="*100)
            print(f"|{" "* 42}Student Record{" "* 42}|")
            print("="*100)
            try:
                with open("students.txt", "r") as f:
                    for line in f:
                        data = line.strip().split("|")
                        print("-"*100)
                        print(f" ID: {data[0]} | Name: {data[1]} | Course: {data[2]} | Year: {data[3]}")
                    print("-"*100)
            except Exception as e:
                print(f"Error: {e}")
        case "3":
            print("="*30)
            print("| Update Student Information |")
            print("="*30)
            sid = input("Enter ID: ")

            found = False
            try:
                with open("students.txt", "r") as f:
                    for line in f:
                        data = line.strip().split("|")
                        if sid == data[0]:
                            found = True
            except Exception as e:
                print(f"Error: {e}")
            if found:
                student_info()
                if sid == "" or fname == "" or mname == "" or lname == "" or course == "" or year == "":
                    print("ID can't be blank")
                else:
                    try:
                        with open("students.txt", "r") as f:
                            lines = f.readlines()
                        with open("students.txt", "w") as f:
                            for line in lines:
                                data = line.strip().split("|")
                                if data[0] != sid:
                                    f.write(line)
                            write()
                            print("Student Information has been updated!")
                    except Exception as e:
                        print(f"Error: {e}")
            else:
                print("Student ID was not found!")
        case "4":
            print("="*30)
            print("| Delete Student Information |")
            print("="*30)
            sid = input("Enter ID: ")
            found = False
            try:
                with open("students.txt", "r") as f:
                    for line in f:
                        data = line.strip().split("|")
                        if sid == data[0]:
                            found = True
            except Exception as e:
                print(f"Error: {e}")
            if found:
                verify = input("Delete student information? (y/n): ").lower()
                if verify == "y":
                    try:
                        with open("students.txt", "r") as f:
                            lines = f.readlines()
                        with open("students.txt", "w") as f:
                            for line in lines:
                                data = line.strip().split("|")
                                if data[0] != sid:
                                    f.write(line)
                            print("Student information has been deleted")
                    except Exception as e:
                        print(f"Error: {e}")
                else:
                    print("Student information was not deleted!")
            else:
                print("Student ID was not found")
        case "5":
            print("Closing system...")
            break
        case _:
            print("Invalid input")