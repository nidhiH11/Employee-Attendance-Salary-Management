
import csv

FILE = "employees.csv"

# Add a new employee
def add_employee():
    emp_id = input("Enter ID: ")
    name = input("Enter Name: ")
    salary = int(input("Enter Salary per day: "))

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([emp_id, name, 0, salary])
    print("✅ Employee added successfully!")

# Mark attendance
def mark_attendance():
    emp_id = input("Enter Employee ID: ")
    rows = []
    found = False

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        rows = list(reader)

    for row in rows:
        if row[0] == emp_id:
            row[2] = str(int(row[2]) + 1)
            found = True

    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    if found:
        print("✅ Attendance marked!")
    else:
        print("❌ Employee not found!")

# Calculate salary
def calculate_salary():
    emp_id = input("Enter Employee ID: ")

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[0] == emp_id:
                total = int(row[2]) * int(row[3])
                print(f"💰 {row[1]}'s Salary = ₹{total}")
                return
    print("❌ Employee not found!")

# Show all employees
def show_employees():
    with open(FILE, "r") as f:
        reader = csv.reader(f)
        print("\n--- Employee Records ---")
        for row in reader:
            print(row)

# Main program
def main():

    try:
        open(FILE, "x").write("ID,Name,AttendanceDays,SalaryPerDay\n")
    except FileExistsError:
        pass

    while True:
        print("\n1. Add Employee")
        print("2. Mark Attendance")
        print("3. Calculate Salary")
        print("4. Show Employees")
        print("5. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            mark_attendance()
        elif choice == "3":
            calculate_salary()
        elif choice == "4":
            show_employees()
        elif choice == "5":
            break
        else:
            print("❌ Invalid choice!")

if __name__ == "__main__":
    main()
