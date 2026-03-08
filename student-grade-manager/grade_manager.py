# Student Grade Manager
# Author: Aditya Jha

students = {}
def add_student(name, grades):
    students[name] = grades
    print(f"Student '{name}' added successfully!")

def calculate_average(grades):
    return sum(grades) / len(grades)

def get_letter_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"
def display_report():
    if not students:
        print("No students found!")
        return

    print("\n" + "="*50)
    print(f"{'STUDENT GRADE REPORT':^50}")
    print("="*50)
    print(f"{'Name':<20} {'Average':<15} {'Grade':<10}")
    print("-"*50)

    for name, grades in students.items():
        avg = calculate_average(grades)
        letter = get_letter_grade(avg)
        print(f"{name:<20} {avg:<15.2f} {letter:<10}")

    print("="*50)
def find_topper():
    if not students:
        print("No students found!")
        return

    topper = max(students, key=lambda x: calculate_average(students[x]))
    avg = calculate_average(students[topper])
    print(f"\n🏆 Topper: {topper} with average {avg:.2f}")

def find_lowest():
    if not students:
        print("No students found!")
        return

    lowest = min(students, key=lambda x: calculate_average(students[x]))
    avg = calculate_average(students[lowest])
    print(f"\nLowest: {lowest} with average {avg:.2f}")
def main():
    print("📚 Welcome to Student Grade Manager!")

    add_student("Aditya", [85, 90, 78, 92, 88])
    add_student("Rahul", [70, 75, 80, 65, 72])
    add_student("Riya", [95, 98, 92, 96, 99])
    add_student("Ankit", [60, 55, 65, 58, 62])

    while True:
        print("\nMenu:")
        print("1. Add Student")
        print("2. View Report")
        print("3. Find Topper")
        print("4. Find Lowest Scorer")
        print("5. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter student name: ")
            grades_input = input("Enter grades separated by commas (e.g. 85,90,78): ")
            grades = list(map(float, grades_input.split(",")))
            add_student(name, grades)
        elif choice == "2":
            display_report()
        elif choice == "3":
            find_topper()
        elif choice == "4":
            find_lowest()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()