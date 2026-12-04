import string

from Lib import re


print ("Hello, World!")


def square(number):
    return number * number
result = square(5)
print("The square of 5 is:", result)


def fahrenheit(degree_c):
    degree_f = (9/5) * degree_c + 32
    return degree_f

temp_c = 25
temp_f = fahrenheit(temp_c)
print("The temperature in Fahrenheit is:", temp_f)



def print_highest_mark(marks):
    print(max(marks))
def hightest_mark(marks):
    return max(marks)

marks=[78, 92, 85]

top = hightest_mark(marks)
print (top + 5)


s="Hello World!"
print(s.upper())
print(s.lower())
print(s.replace("World", "Python")) 
print (len(s))
print(s.capitalize())
print(s.split(" "))

def greet_user():

    #input first and lastname
    name= input("Enter first & last name separated by single space: ")

    #find the space between first and last name, then slice the string to get first and last name separately, capitalize them and print them in a greeting message.
    space = name.find(" ")

    #capitalize first and last name
    first_name = name[:space].capitalize()
    last_name = name[space + 1:].capitalize()

    #print first and last name in a greeting message
    print(f"Hi {first_name} {last_name}")

greet_user()


name= "isablel "
height= 1.75
s= "Name: {0}, Height: {1:.2f}".format(name, height)
print(s)    





#Temprature conversion from Celsius to Fahrenheit


temperature = input("Enter temperature (e.g. C11): ")

if temperature.startswith("C"):
    while True:
        celsius = float(temperature[1:])
        fahrenheit = (celsius * 9 / 5) + 32
        print("Fahrenheit =", fahrenheit)
        break   
        print("Incorrect format. Please use correct prefix")
else:
    print("Incorrect format. Please use correct prefix")



#Temprature conversion from Fahrenheit to Celsius

temperature = input("Enter temperature (F11): ")

if temperature.startswith("F"):
    while True:
        fahrenheit = float(temperature[1:])
        celsius = (fahrenheit - 32) * 5 / 9
        print("Celsius =", celsius)
        break
        print("Incorrect format. Please use correct prefix")
else:
    print("Incorrect format. Please use correct prefix")


#  Bug TRACKING SYSTEM

def get_input():

    print("=" * 60)
    print(" BUG TRACKING SYSTEM ")
    print("=" * 60)
    print()

    # Basic Bug Information
    project_name = input("Enter the Software name: ").strip()
    bug_id = input("Enter the bug ID: ").strip()
    bug_description = input("Enter the bug description: ").strip()

    # checking Severity Score
    while True:
        severity_input = input("Enter the bug severity score (1–5): ").strip()
        if not severity_input.isdigit():
            print("Kindly enter a valid integer between 1 and 5")
        elif int(severity_input) < 1 or int(severity_input) > 5:
            print("Severity must be between 1 and 5. Please try again.")
        else:
            severity = int(severity_input)
            break

    #Estimated Hours
    while True:
        hours_input = input("Enter the estimated hours required to fix the bug: ").strip()
        cleaned_hours = hours_input.replace(".", "", 1)
        if not cleaned_hours.isdigit() or hours_input.startswith("."):
            print("⚠  Please enter a valid positive number.")
        elif float(hours_input) <= 0:
            print("Hours must be greater than 0. Please try again.")
        else:
            estimated_hours = float(hours_input)
            break

    # --- Developer's Hourly Rate ---
    while True:
        rate_input = input("Enter the developer's hourly rate ($): ").strip()
        cleaned_rate = rate_input.replace(".", "", 1)
        if not cleaned_rate.isdigit() or rate_input.startswith("."):
            print("Please enter a valid positive number.")
        elif float(rate_input) <= 0:
            print("Hourly rate must be greater than 0. Please try again.")
        else:
            hourly_rate = float(rate_input)
            break

    #is regenerable
    while True:
        reproducible_input = input("Is the bug reproducible? (yes/no): ").strip().lower()
        if reproducible_input == "yes":
            reproducible = True
            break
        elif reproducible_input == "no":
            reproducible = False
            break
        else:
            print("Please enter 'yes' or 'no'.")

    return (
        project_name,
        bug_id,
        bug_description,
        severity,
        estimated_hours,
        hourly_rate,
        reproducible,
    )


def calculate_costs(estimated_hours, hourly_rate):
    """Calculate fixing cost, testing time, and total time/cost."""
    fixing_cost = estimated_hours * hourly_rate
    testing_time = estimated_hours * 0.25
    total_time = estimated_hours + testing_time
    total_cost = total_time * hourly_rate
    return fixing_cost, testing_time, total_time, total_cost


def evaluate_bug(severity, estimated_hours, total_cost, reproducible):
    """Use comparison operators to evaluate the bug status."""
    is_critical = severity >= 4
    requires_long_fix = estimated_hours > 8
    cost_exceeds_budget = total_cost > 1000
    requires_urgent_attention = is_critical and reproducible
    return is_critical, requires_long_fix, cost_exceeds_budget, requires_urgent_attention


def get_severity_label(severity):
    """Return a human-readable label for the severity score."""
    if severity == 1:
        return "Low"
    elif severity == 2:
        return "Minor"
    elif severity == 3:
        return "Moderate"
    elif severity == 4:
        return "High"
    elif severity == 5:
        return "Critical"
    else:
        return "Unknown"


def display_report(
    project_name,
    bug_id,
    bug_description,
    severity,
    estimated_hours,
    hourly_rate,
    reproducible,
    fixing_cost,
    testing_time,
    total_time,
    total_cost,
    is_critical,
    requires_long_fix,
    cost_exceeds_budget,
    requires_urgent_attention,
):
    """Display a formatted bug report using f-strings."""
    severity_label = get_severity_label(severity)

    print()
    print("=" * 60)
    print("  BUG REPORT ")
    print("=" * 60)
    print()
    print(f"  Project Name           : {project_name}")
    print(f"  Bug ID                 : {bug_id}")
    print(f"  Description            : {bug_description}")
    print(f"  Severity               : {severity}/5 ({severity_label})")
    print(f"  Reproducible           : {'Yes' if reproducible else 'No'}")
    print()
    print("-" * 60)
    print("          COST & TIME ANALYSIS ")
    print("-" * 60)
    print()
    print(f"  Developer Hourly Rate  : ${hourly_rate:,.2f}")
    print(f"  Estimated Fixing Hours : {estimated_hours:.2f} hrs")
    print(f"  Estimated Fixing Cost  : ${fixing_cost:,.2f}")
    print()
    print(f"  Testing Time (25%)     : {testing_time:.2f} hrs")
    print()
    print(f"  Total Development Time : {total_time:.2f} hrs")
    print(f"  Total Estimated Cost   : ${total_cost:,.2f}")
    print()
    print("-" * 60)
    print("  EVALUATION RESULTS")
    print("-" * 60)
    print()
    print("  Is the bug critical (severity >= 4)?")
    print(f"      ➜ {' YES — This is a critical bug.' if is_critical else ' NO — Severity is below critical threshold.'}")
    print()
    print("  Does fixing require more than 8 hours?")
    print(f"      ➜ {' YES — Extended effort needed.' if requires_long_fix else ' NO — Can be resolved within 8 hours.'}")
    print()
    print("  Does total estimated cost exceed $1,000?")
    print(f"      ➜ {' YES — Cost exceeds $1,000 budget threshold.' if cost_exceeds_budget else ' NO — Cost is within $1,000 budget.'}")
    print()
    print("  Does the bug require urgent attention (critical & reproducible)?")
    print(f"      ➜ {' YES — URGENT: This bug is critical AND reproducible!' if requires_urgent_attention else ' NO — Does not meet urgent attention criteria.'}")
    print()
    print("=" * 60)

    if requires_urgent_attention:
        print("PRIORITY: IMMEDIATE ACTION REQUIRED")
    elif is_critical:
        print("PRIORITY: HIGH — Address in current sprint")
    elif requires_long_fix or cost_exceeds_budget:
        print("PRIORITY: MEDIUM — Schedule for upcoming sprint")
    else:
        print("PRIORITY: LOW — Can be addressed in backlog")

    print("=" * 60)
    print()


def main():
    """Main function to run the Bug Tracking System."""
    (
        project_name,
        bug_id,
        bug_description,
        severity,
        estimated_hours,
        hourly_rate,
        reproducible,
    ) = get_input()

    fixing_cost, testing_time, total_time, total_cost = calculate_costs(
        estimated_hours, hourly_rate
    )

    is_critical, requires_long_fix, cost_exceeds_budget, requires_urgent_attention = (
        evaluate_bug(severity, estimated_hours, total_cost, reproducible)
    )

    display_report(
        project_name,
        bug_id,
        bug_description,
        severity,
        estimated_hours,
        hourly_rate,
        reproducible,
        fixing_cost,
        testing_time,
        total_time,
        total_cost,
        is_critical,
        requires_long_fix,
        cost_exceeds_budget,
        requires_urgent_attention,
    )


if __name__ == "__main__":
    main()



#BMI Calculator
def calculate_bmi(weight_kg, height_m):
    """Calculate Body Mass Index (BMI) """
    return weight_kg / (height_m ** 2)


def interpret_bmi(bmi):
    """Interpret BMI score according to standard thresholds."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25.0:  # Covers 18.5 to 24.999...
        return "Normal weight"
    elif bmi < 30.0:  # Covers 25.0 to 29.999...
        return "Overweight"
    else:             # 30.0 or more
        return "Obese"


def main():
    print("--- BMI Calculator ---")
    weight = float(input("Enter weight in kilograms (kg): "))
    height = float(input("Enter height in meters (m): "))

    if weight <= 0 or height <= 0:
        print("Weight and height must be positive numbers.")
        return

    bmi = calculate_bmi(weight, height)
    category = interpret_bmi(bmi)

    print(f"\nYour BMI score is: {bmi:.2f}")
    print(f"Category: {category}")


if __name__ == "__main__":
    main()





#---------------------------------------#
#_______________________________________#
#Book Management System
def add_book(books, title, author):
    """Add a book dictionary if a book with the same title does not already exist."""
    for book in books:
        if book["title"].lower() == title.lower():
            print(f"'{book['title']}' already exists in the collection.")
            return

    books.append({"title": title, "author": author})
    print(f"Added '{title}' by {author} to the collection.")


def remove_book(books, title):
    """Remove a book by title if it exists in the collection."""
    for index, book in enumerate(books):
        if book["title"].lower() == title.lower():
            removed = books.pop(index)
            print(f"Removed '{removed['title']}' by {removed['author']}.")
            return

    print(f"Book '{title}' not found in the collection.")


def search_book(books, title):
    """Search for a book by title and print the required status message."""
    for book in books:
        if book["title"].lower() == title.lower():
            print(f"Book found: {book['title']} by {book['author']}")
            return

    print("Book not found")


def process_command(books, user_input):
    """Parse and execute ADD, REMOVE, or SEARCH commands."""
    command_line = user_input.strip()
    if not command_line:
        print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")
        return

    parts = command_line.split(maxsplit=1)
    command = parts[0].upper()

    if len(parts) < 2 or not parts[1].strip():
        print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")
        return

    argument = parts[1].strip()

    if command == "ADD":
        if "," not in argument:
            print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")
            return
        title_part, author_part = argument.split(",", maxsplit=1)
        title = title_part.strip()
        author = author_part.strip()
        if not title or not author:
            print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")
            return
        add_book(books, title, author)

    elif command == "REMOVE":
        remove_book(books, argument)

    elif command == "SEARCH":
        search_book(books, argument)

    else:
        print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")


def main():
    books = []
    print("=== Simple Book Management System ===")
    print("Commands:")
    print("  ADD title, author")
    print("  REMOVE title")
    print("  SEARCH title")
    print("  EXIT")

    while True:
        user_input = input("\nEnter command: ").strip()
        if user_input.upper() == "EXIT":
            print("Goodbye!")
            break
        process_command(books, user_input)


if __name__ == "__main__":
    main()





 