filename = "students.txt"

def add_student():
    roll = input("Enter Roll Number: ").strip()
    if not roll.isdigit():
        print("Roll must be a number!")
        return
    name = input("Enter Student Name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return
    marks = input("Enter Student's Marks (0-100): ").strip()
    if not marks.isdigit() or not (0 <= int(marks) <= 100):
        print("Marks must be between 0 and 100!")
        return

    with open(filename, "a") as f:
        f.write(f"{roll},{name},{marks}\n")
    print("Student Added Successfully")

# SAFE VIEW FUNCTION
def view_students():
    try:
        with open(filename, "r") as f:
            lines = f.readlines()

        if not lines:
            print("No Student Record Found")
            return

        print("\n-- All Student's Record --\n")
        valid_found = False

        for line in lines:
            line = line.strip()
            if not line:  # Skip blank lines
                continue

            parts = line.split(",")  # Split into list
            if len(parts) != 3:  # Skip bad lines
                print(f"[Warning] Skipping invalid line: {line}")
                continue

            roll, name, marks = parts
            print(f'Roll.No:{roll}, Name:{name}, Marks:{marks}')
            print()
            valid_found = True

        if not valid_found:
            print("No valid student records found.")

    except FileNotFoundError:
        print("File not found. Add a record first.")

def search_student():
    roll = input("Enter Roll Number To Search: ").strip()
    found = False
    try:
        with open(filename, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                if len(parts) != 3:
                    continue
                r, name, marks = parts
                if r == roll:
                    print(f'Roll.No:{r}, Name:{name}, Marks:{marks}')
                    found = True
                    break
        if not found:
            print(f'Student with Roll Number {roll} Not Found')
    except FileNotFoundError:
        print("File Not Found. Add Student Records First.")

def delete_student():
    roll = input("Enter the Roll Number to Delete: ").strip()
    found = False
    try:
        with open(filename, "r") as f:
            lines = f.readlines()
        with open(filename, "w") as f:
            for line in lines:
                parts = line.strip().split(",")
                if len(parts) == 3 and parts[0] != roll:
                    f.write(line + "\n")
                else:
                    found = True
        if found:
            print(f"Student with Roll Number {roll} Deleted Successfully")
        else:
            print(f"Student with Roll Number {roll} Not Found")
    except FileNotFoundError:
        print("File Not Found. Add Student Records First.")

# MENU
while True:
    print("\n==== Student Report Card ====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")
    choice = input("Enter Your Choice (1-5): ")
    if choice == '1':
        add_student()
    elif choice == '2':
        view_students()
    elif choice == '3':
        search_student()
    elif choice == '4':
        delete_student()
    elif choice == '5':
        print("Exiting the Program. Goodbye!")
        break
    else:
        print("Invalid Choice. Enter 1-5 Only.")