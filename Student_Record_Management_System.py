# Student Record Management System
# PROG103_Assignment1
# Demonstrates structured programming principles

import datetime

# Constants
MAX_STUDENTS = 100
SCHOOL_NAME = "SIERRA LEONE COMMUNITY SCHOOL"
CURRENT_YEAR = 2026

# Global list to store student records
students = []


# ==================== FUNCTION 1: Add Student Record ====================
def add_student():
    """Function to add a new student record"""
    print("\n" + "=" * 50)
    print("ADD NEW STUDENT RECORD")
    print("=" * 50)

    # Input validation using while loop
    while True:
        student_id = input("Enter Student ID (e.g., SL2024001): ").strip()
        if student_id:
            # Check if ID already exists
            id_exists = False
            for student in students:
                if student['id'] == student_id:
                    id_exists = True
                    break
            if id_exists:
                print("Error: Student ID already exists. Please enter a unique ID.")
                continue
            break
        print("Student ID cannot be empty.")

    while True:
        name = input("Enter Student Name: ").strip().upper()
        if name:
            break
        print("Name cannot be empty.")

    while True:
        try:
            age = int(input("Enter Student Age (5-25): "))
            if 5 <= age <= 25:
                break
            print("Age must be between 5 and 25.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    while True:
        gender = input("Enter Gender (M/F): ").strip().upper()
        if gender in ['M', 'F']:
            break
        print("Please enter M or F.")

    while True:
        grade = input("Enter Grade (1-12): ").strip()
        if grade.isdigit() and 1 <= int(grade) <= 12:
            grade = int(grade)
            break
        print("Grade must be between 1 and 12.")

    # Create student record dictionary
    student = {
        'id': student_id,
        'name': name,
        'age': age,
        'gender': gender,
        'grade': grade,
        'enrollment_date': datetime.datetime.now().strftime("%Y-%m-%d")
    }

    students.append(student)
    print(f"\nSUCCESS: Student {name} (ID: {student_id}) has been added!")
    print(f"Total students enrolled: {len(students)}")

    return student


# ==================== FUNCTION 2: Display All Students ====================
def display_all_students():
    """Function to display all student records"""
    print("\n" + "=" * 70)
    print(f"{SCHOOL_NAME} - STUDENT RECORDS")
    print("=" * 70)
    print(f"Generated on: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 70)

    # Check if there are any students
    if not students:
        print("No student records found.")
        print("-" * 70)
        print(f"Total Students: 0")
        return

    # Display header
    print(f"{'ID':<12} {'NAME':<20} {'AGE':<6} {'GENDER':<8} {'GRADE':<6} {'ENROLLMENT DATE':<15}")
    print("-" * 70)

    # Display each student using a for loop
    for student in students:
        print(f"{student['id']:<12} {student['name']:<20} {student['age']:<6} "
              f"{student['gender']:<8} {student['grade']:<6} {student['enrollment_date']:<15}")

    print("-" * 70)
    print(f"Total Students: {len(students)}")
    print(f"Average Age: {calculate_average_age():.1f}")

    # Grade distribution using decision structures
    print("\nGRADE DISTRIBUTION:")
    grade_counts = {}
    for student in students:
        grade = student['grade']
        if grade in grade_counts:
            grade_counts[grade] += 1
        else:
            grade_counts[grade] = 1

    for grade in sorted(grade_counts.keys()):
        print(f"  Grade {grade}: {grade_counts[grade]} student(s)")


# ==================== FUNCTION 3: Search Student ====================
def search_student():
    """Function to search for a student by ID or Name"""
    global search_id
    print("\n" + "=" * 50)
    print("SEARCH STUDENT")
    print("=" * 50)
    print("Search by:")
    print("1. Student ID")
    print("2. Student Name")

    while True:
        try:
            choice = int(input("Enter your choice (1-2): "))
            if choice in [1, 2]:
                break
            print("Please enter 1 or 2.")
        except ValueError:
            print("Invalid input. Please enter 1 or 2.")

    results = []

    if choice == 1:
        search_id = input("Enter Student ID: ").strip()
        for student in students:
            if student['id'] == search_id:
                results.append(student)
                break
    else:
        search_name = input("Enter Student Name (or partial): ").strip().upper()
        for student in students:
            if search_name in student['name']:
                results.append(student)

    # Display results
    if not results:
        print(f"\nNo student found matching '{search_id if choice == 1 else search_name}'")
        return

    print(f"\nFound {len(results)} student(s):")
    print("-" * 70)
    for student in results:
        print(f"ID: {student['id']}")
        print(f"Name: {student['name']}")
        print(f"Age: {student['age']}")
        print(f"Gender: {'Male' if student['gender'] == 'M' else 'Female'}")
        print(f"Grade: {student['grade']}")
        print(f"Enrollment Date: {student['enrollment_date']}")
        print("-" * 70)


# ==================== FUNCTION 4: Update Student Record ====================
def update_student():
    """Function to update an existing student record"""
    print("\n" + "=" * 50)
    print("UPDATE STUDENT RECORD")
    print("=" * 50)

    if not students:
        print("No student records to update.")
        return

    student_id = input("Enter Student ID to update: ").strip()

    # Find student
    student_to_update = None
    -1
    for i, student in enumerate(students):
        if student['id'] == student_id:
            student_to_update = student
            index = i
            break

    if not student_to_update:
        print(f"Student with ID {student_id} not found.")
        return

    # Display current information
    print(f"\nCurrent Information for {student_to_update['name']}:")
    print(f"Name: {student_to_update['name']}")
    print(f"Age: {student_to_update['age']}")
    print(f"Grade: {student_to_update['grade']}")

    print("\nWhat would you like to update?")
    print("1. Name")
    print("2. Age")
    print("3. Grade")
    print("4. All Information")

    while True:
        try:
            update_choice = int(input("Enter choice (1-4): "))
            if update_choice in [1, 2, 3, 4]:
                break
            print("Please enter a valid choice.")
        except ValueError:
            print("Invalid input.")

    if update_choice == 1 or update_choice == 4:
        new_name = input("Enter new name: ").strip().upper()
        if new_name:
            student_to_update['name'] = new_name

    if update_choice == 2 or update_choice == 4:
        while True:
            try:
                new_age = int(input("Enter new age (5-25): "))
                if 5 <= new_age <= 25:
                    student_to_update['age'] = new_age
                    break
                print("Age must be between 5 and 25.")
            except ValueError:
                print("Invalid input.")

    if update_choice == 3 or update_choice == 4:
        while True:
            new_grade = input("Enter new grade (1-12): ")
            if new_grade.isdigit() and 1 <= int(new_grade) <= 12:
                student_to_update['grade'] = int(new_grade)
                break
            print("Grade must be between 1 and 12.")

    print(f"\nSUCCESS: Student record updated successfully!")


# ==================== FUNCTION 5: Delete Student Record ====================
def delete_student():
    """Function to delete a student record"""
    print("\n" + "=" * 50)
    print("DELETE STUDENT RECORD")
    print("=" * 50)

    if not students:
        print("No student records to delete.")
        return

    student_id = input("Enter Student ID to delete: ").strip()

    # Find student
    student_to_delete = None
    for student in students:
        if student['id'] == student_id:
            student_to_delete = student
            break

    if not student_to_delete:
        print(f"Student with ID {student_id} not found.")
        return

    # Confirm deletion
    print(f"\nStudent to delete: {student_to_delete['name']} (ID: {student_to_delete['id']})")
    confirm = input("Are you sure you want to delete this record? (Y/N): ").strip().upper()

    if confirm == 'Y':
        students.remove(student_to_delete)
        print(f"\nSUCCESS: Student record deleted successfully!")
        print(f"Remaining students: {len(students)}")
    else:
        print("Deletion cancelled.")


# ==================== HELPER FUNCTION: Calculate Average Age ====================
def calculate_average_age():
    """Helper function to calculate average age of all students"""
    if not students:
        return 0

    total_age = 0
    for student in students:
        total_age += student['age']

    return total_age / len(students)


# ==================== FUNCTION 6: Generate Statistics Report ====================
def generate_statistics():
    """Function to generate statistical report about students"""
    print("\n" + "=" * 60)
    print("STUDENT STATISTICS REPORT")
    print("=" * 60)

    if not students:
        print("No student records available for statistics.")
        return

    total_students = len(students)

    # Gender statistics
    male_count = 0
    female_count = 0
    for student in students:
        if student['gender'] == 'M':
            male_count += 1
        else:
            female_count += 1

    # Grade level statistics
    primary_count = 0  # Grades 1-6
    junior_count = 0  # Grades 7-9
    senior_count = 0  # Grades 10-12

    for student in students:
        grade = student['grade']
        if 1 <= grade <= 6:
            primary_count += 1
        elif 7 <= grade <= 9:
            junior_count += 1
        else:
            senior_count += 1

    # Age group statistics
    young_count = 0  # Ages 5-10
    teen_count = 0  # Ages 11-17
    adult_count = 0  # Ages 18-25

    for student in students:
        age = student['age']
        if 5 <= age <= 10:
            young_count += 1
        elif 11 <= age <= 17:
            teen_count += 1
        else:
            adult_count += 1

    print(f"\n1. TOTAL ENROLLMENT:")
    print(f"   Total Students: {total_students}")
    print(f"   Average Age: {calculate_average_age():.1f} years")

    print(f"\n2. GENDER DISTRIBUTION:")
    print(f"   Male: {male_count} ({male_count / total_students * 100:.1f}%)")
    print(f"   Female: {female_count} ({female_count / total_students * 100:.1f}%)")

    print(f"\n3. GRADE LEVEL BREAKDOWN:")
    print(f"   Primary (Grades 1-6): {primary_count} ({primary_count / total_students * 100:.1f}%)")
    print(f"   Junior Secondary (7-9): {junior_count} ({junior_count / total_students * 100:.1f}%)")
    print(f"   Senior Secondary (10-12): {senior_count} ({senior_count / total_students * 100:.1f}%)")

    print(f"\n4. AGE GROUP BREAKDOWN:")
    print(f"   Young Children (5-10): {young_count} ({young_count / total_students * 100:.1f}%)")
    print(f"   Teenagers (11-17): {teen_count} ({teen_count / total_students * 100:.1f}%)")
    print(f"   Young Adults (18-25): {adult_count} ({adult_count / total_students * 100:.1f}%)")

    print("\n" + "=" * 60)


# ==================== FUNCTION 7: Display Menu ====================
def display_menu():
    """Function to display the main menu"""
    print("\n" + "=" * 50)
    print(f" {SCHOOL_NAME}")
    print(" STUDENT RECORD MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Add New Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Student Record")
    print("5. Delete Student Record")
    print("6. Generate Statistics Report")
    print("7. Exit System")
    print("-" * 50)


# ==================== MAIN PROGRAM ====================
def main():
    """Main program function - entry point of the application"""
    print("\n" + "=" * 60)
    print(" WELCOME TO THE STUDENT RECORD MANAGEMENT SYSTEM")
    print(" SUPPORTING QUALITY EDUCATION IN SIERRA LEONE")
    print("=" * 60)
    print(f"System initialized: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Maximum capacity: {MAX_STUDENTS} students")

    # Main program loop
    while True:
        display_menu()

        try:
            choice = int(input("Enter your choice (1-7): "))

            # Decision structure using if-elif-else
            if choice == 1:
                add_student()
            elif choice == 2:
                display_all_students()
            elif choice == 3:
                search_student()
            elif choice == 4:
                update_student()
            elif choice == 5:
                delete_student()
            elif choice == 6:
                generate_statistics()
            elif choice == 7:
                print("\n" + "=" * 50)
                print("Thank you for using the Student Record Management System!")
                print(f"Final student count: {len(students)}")
                print(f"Session ended: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                print("=" * 50)
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")

        except ValueError:
            print("Invalid input. Please enter a number between 1 and 7.")

        # Pause before showing menu again
        input("\nPress Enter to continue...")


# Program entry point
if __name__ == "__main__":
    main()