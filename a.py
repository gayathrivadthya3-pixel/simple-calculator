# Study Tracker - Daily Study Hours Monitoring System

# Dictionary to store date and study hours
study_data = {}

def add_study_hours():
    date = input("Enter date (DD-MM-YYYY): ")
    
    try:
        hours = float(input("Enter study hours for the day: "))
        
        if hours < 0:
            print("Study hours cannot be negative!")
            return
        
        study_data[date] = hours
        print("Study hours added successfully!\n")
    
    except ValueError:
        print("Invalid input! Please enter numeric value for hours.\n")

def view_all_records():
    if not study_data:
        print("No study records found.\n")
        return
    
    print("\n--- Study Records ---")
    for date, hours in study_data.items():
        print(f"{date} : {hours} hours")
    print()

def total_study_hours():
    total = sum(study_data.values())
    print(f"\nTotal Study Hours: {total} hours\n")

def average_study_hours():
    if not study_data:
        print("No records to calculate average.\n")
        return
    
    average = sum(study_data.values()) / len(study_data)
    print(f"\nAverage Daily Study Hours: {average:.2f} hours\n")

def menu():
    while True:
        print("==== Study Tracker Menu ====")
        print("1. Add Study Hours")
        print("2. View All Records")
        print("3. View Total Study Hours")
        print("4. View Average Study Hours")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_study_hours()
        elif choice == "2":
            view_all_records()
        elif choice == "3":
            total_study_hours()
        elif choice == "4":
            average_study_hours()
        elif choice == "5":
            print("Exiting Study Tracker. Stay consistent! 💪")
            break
        else:
            print("Invalid choice! Please try again.\n")

# Run the program
menu()
