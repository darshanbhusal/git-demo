data = open("junk.txt") # Default is open for reading
for line in data: # Processes file line by line
    print(line[0:-1]) # Print the line without its final \n char
data.close()# Do not need the file any more


data = open("junk.txt") # Default is open for reading
for line in data: # Processes file line by line
    print(line[0:3]) # Print the line without its final \n char
data.close()# Do not need the file any more




data = open("junk.txt")
lines = data.readlines() # Get a list of all the lines in the file
for line in lines: # Processes file line by line
    print(line[0:-1]) # Print the line without its final \n char
data.close()


infile = open("mean_temprature.txt", "r")
mean_temps = []
for line in infile:
        data = line.split()
        mean_temp = float(data[3])
        mean_temps.append(mean_temp)
print(max(mean_temps))
infile.close()


#christchurch sunshine exercise
with open("christchurch_sunshine.csv", encoding="utf-8") as file:  

    line = file.readline()  

    while line and line.strip():  

        line = file.readline()  

    file.readline() # Skip the section heading.  

    file.readline() # Skip the column header.  

    for line in file:  

        if not line.strip():  

            break  

        fields = line.strip().split(",")  

        date = fields[1]  

        print(int(date[4:6]), int(date[6:8]), float(fields[3]))  



def process_data_line(line):  
    fields = line.strip().split(",")  
    date = fields[1]  
    month = int(date[4:6])  
    day = int(date[6:8])  
    sunshine = float(fields[3])  
    print(month, day, sunshine)  

with open("christchurch_sunshine.csv", encoding="utf-8") as file:  
    # Read through the station information until the first blank line.  
    line = file.readline()  
    while line and line.strip():  
        line = file.readline()  

    file.readline() # Skip the section heading.  
    file.readline() # Skip the column header.  
    
    for line in file:  
        if not line.strip():  
            break  
        process_data_line(line)  


with open("christchurch_sunshine.csv", encoding="utf-8") as file:
    # Skip station information until the first blank line.
    line = file.readline()
    while line and line.strip():
        line = file.readline()

    file.readline()  # Skip "Sunshine: Daily".
    file.readline()  # Skip the column header.

    with open("christchurch_sunshine_output.csv", "w", encoding="utf-8") as output:
        output.write("month,day,sunshine_hours\n")

        for line in file:
            if not line.strip():
                break

            fields = line.strip().split(",")
            date = fields[1]
            month = int(date[4:6])
            day = int(date[6:8])
            sunshine = float(fields[3])
            output.write(f"{month},{day},{sunshine:.3f}\n")





names = ["Ana", "Ben", "Chen"]
for name in names:
    print(f"Hi {name}!")




#Text-file Lab Tasks
with open("demo_file.txt", encoding="utf-8-sig") as source:
    lines = source.readlines()

print("Line count:", len(lines))
print("First line:", lines[0].strip())



#Text-file Lab Tasks
with open("demo_file.txt", encoding="utf-8-sig") as file:
    lines = file.readlines()

# Print the first five lines.
for line in lines[:5]:
    print(line.rstrip())

# Count lines containing "fairy", ignoring capitalisation.
fairy_count = 0

for line in lines:
    if "fairy" in line.lower():
        fairy_count += 1

summary = f"Lines containing 'fairy': {fairy_count}"
print(summary)

with open("summary.txt", "w", encoding="utf-8") as output:
    output.write(summary + "\n")





#set operations
group_a = {"Ana", "Ben"}
group_b = {"Ben", "Chen"}

print(group_a.intersection(group_b))

#Symmetric Difference, Union, Intersection
farmyard_animals = {"goat", "dog", "pig"}
household_pets = {"goldfish", "gerbil", "cat", "dog"}

print(household_pets.union(farmyard_animals))
{'cat', 'goat', 'dog', 'goldfish', 'gerbil', 'pig'}

print(household_pets.intersection(farmyard_animals))

print(household_pets.symmetric_difference(farmyard_animals))
{'pig', 'goldfish', 'gerbil', 'cat', 'goat'}


#Library Module Lab Tasks
import math

import pip
print(math.pi)
print(math.sqrt(23.456))


from math import pi, sqrt
print(pi)
print(sqrt(23.456))


#Namespaces Lab Tasks
import math

pi = 3 # A 'global' variable
print("Global pi =", pi)

def myfunc():
    pi = 4 # A local variable
    print("Pi in myfunc =", pi)

myfunc()

print("Global pi =", pi)
print("Math pi = ", math.pi)

#Assigning to a global variable inside a function
x = 10
def blah():
    global x
    print("In blah, x =", x)
    x = 20

print("Initially, x =", x)
blah()
print("Post-blah, x =", x)


#Default Parameter Values Lab Tasks
def find_first(item, data, start_index=0):
    """The index of the first occurrence of item in data,
    starting at start_index or -1 if not found """
    index = -1
    for i in range(start_index, len(data)):
        if data[i] == item and index == -1:
            index = i
    return index


print(find_first(10, [4, 10, 20, 10, 30]))              # 1
print(find_first(10, [4, 10, 20, 10, 30], start_index=2))  # 3
print(find_first(99, [4, 10, 20, 10, 30]))              # -1

#variable numbers of arguements
print(max(1, 2, 3, -34, 453, 22))
def our_max(first, *rest):
    biggest = first
    for value in rest:
        if value > biggest:
            biggest = value
    return biggest
print(our_max(5, 4, 3, 2, 43, 2))




def foo(x=42):
    print(x)
def foo2(x, y=10, *z):
    print(x, y, z)
foo(15)


#Kwargs 
def kwarg_demo( ** kwargs):
    print(kwargs)

kwarg_demo(name="Fred", age=20)





#Create a simple database and table
import sqlite3
conn = sqlite3.connect("example.db")
cursor = conn.cursor()
cursor.execute("""
   CREATE TABLE IF NOT EXISTS users (
       id INTEGER PRIMARY KEY,
       name TEXT NOT NULL
   )
""")
conn.commit()
conn.close()





# 1. Connect to database
conn = sqlite3.connect("example.db")
cursor = conn.cursor()
 
# 2. Create table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL
    )
""")
 
# 3. Insert a user
cursor.execute("""
    INSERT INTO users (name)
    VALUES (?)
""", ("YourName",))
 
conn.commit()
 
# 4. Retrieve all users
cursor.execute("SELECT * FROM users")
 
users = cursor.fetchall()
 
# 5. Display users
print("Registered Users:")
 
for user in users:
    print(user)
 
# 6. Close connection
conn.close()



 #sql insert data

import sqlite3

conn = sqlite3.connect("example.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS users")

cursor.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    address TEXT,
    email TEXT UNIQUE,
    phone TEXT
)
""")

users = [
    ("Mia Chen", "Albany, Auckland", "mia@example.com", "0211234567"),
    ("Noah Patel", "Takapuna, Auckland", "noah@example.com", "0212345678"),
    ("Ava Wilson", "Glenfield, Auckland", "ava@example.com", "0213456789"),
    ("Leo Martin", "Browns Bay, Auckland", "leo@example.com", "0214567890"),
]

cursor.executemany(
    """
    INSERT INTO users (name, address, email, phone)
    VALUES (?, ?, ?, ?)
    ON CONFLICT(email) DO NOTHING
    """,
    users,
)

conn.commit()

cursor.execute("SELECT name, email, phone FROM users ORDER BY id")
for row in cursor.fetchall():
    print(row)

conn.close()



conn.close(); 

#Create Order Table
import sqlite3

conn = sqlite3.connect("example.db")
conn.execute("PRAGMA foreign_keys = ON")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id),
    total_cents INTEGER NOT NULL
)
""")

cursor.execute(
    """
    INSERT INTO orders (user_id, total_cents)
    SELECT id, 2450
    FROM users
    WHERE email = ?
    """,
    ("mia@example.com",),
)

conn.commit()

cursor.execute("SELECT id, user_id, total_cents FROM orders")
for row in cursor.fetchall():
    print(row)

# Commit pending changes before closing the connection.
conn.commit()
conn.close()

#Querying the Database
import sqlite3

conn = sqlite3.connect("example.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM customers")
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()


#selecting specific columns
conn = sqlite3.connect("example.db")
cursor = conn.cursor()

cursor.execute("SELECT name, address FROM customers")
for row in cursor.fetchall():
    print(row)

conn.close()

#Run Selected One
import sqlite3

conn = sqlite3.connect("example.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM customers")
result = cursor.fetchone()
print(result)

conn.close()


#Where Command and ASCe/Desc
import sqlite3

conn = sqlite3.connect("example.db")
cursor = conn.cursor()

sql = "SELECT * FROM customers WHERE address = ?"
cursor.execute(sql, ("Park Lane 38",))
result = cursor.fetchall()
print(result)

sql = "SELECT * FROM customers ORDER BY name ASC"
cursor.execute(sql)
result = cursor.fetchall()
print(result)

sql = "SELECT * FROM customers ORDER BY name DESC"
cursor.execute(sql)
result = cursor.fetchall()
print(result)

conn.close()


#Deleting Records
import sqlite3

conn = sqlite3.connect("example.db")
cursor = conn.cursor()

sql = "DELETE FROM customers WHERE address = ?"
cursor.execute(sql, ("Mountain 21",))
conn.commit()

sql = "DROP TABLE IF EXISTS customers"
cursor.execute(sql)
conn.commit()

conn.close()



#Aesc/Desc order table

import sqlite3

conn = sqlite3.connect("example.db")
conn.execute("PRAGMA foreign_keys = ON")
cursor = conn.cursor()

# Querying the Database
cursor.execute("SELECT * FROM customers")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Selecting specific columns
cursor.execute("SELECT name, address FROM customers")
for row in cursor.fetchall():
    print(row)

# Fetch one row
cursor.execute("SELECT * FROM customers")
result = cursor.fetchone()
print(result)

# Where and Order By
sql = "SELECT * FROM customers WHERE address = ?"
cursor.execute(sql, ("Park Lane 38",))
print(cursor.fetchall())

sql = "SELECT * FROM customers ORDER BY name ASC"
cursor.execute(sql)
print(cursor.fetchall())

sql = "SELECT * FROM customers ORDER BY name DESC"
cursor.execute(sql)
print(cursor.fetchall())

# Deleting records (note: DROP TABLE deletes the entire customers table)
sql = "DELETE FROM customers WHERE address = ?"
cursor.execute(sql, ("Mountain 21",))
conn.commit()

# Order table and add order
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id),
    total_cents INTEGER NOT NULL
)
""")

cursor.execute("""
INSERT INTO orders (user_id, total_cents)
SELECT id, 2450
FROM users
WHERE email = ?
""", ("mia@example.com",))
conn.commit()

# Recreate customers if needed, then query
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    address TEXT
)
""")
conn.commit()

cursor.execute("SELECT * FROM customers")
print(cursor.fetchall())

conn.close()

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    address TEXT
)
""")
conn.commit()

cursor.execute("SELECT * FROM customers")
result = cursor.fetchall()
print(result)




#import sqlite3

conn = sqlite3.connect("example.db")
conn.execute("PRAGMA foreign_keys = ON")
cursor = conn.cursor()

# Users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    address TEXT,
    email TEXT UNIQUE,
    phone TEXT
)
""")

users = [
    ("Mia Chen", "Albany, Auckland", "mia@example.com", "0211234567"),
    ("Noah Patel", "Takapuna, Auckland", "noah@example.com", "0212345678"),
    ("Ava Wilson", "Glenfield, Auckland", "ava@example.com", "0213456789"),
    ("Leo Martin", "Browns Bay, Auckland", "leo@example.com", "0214567890"),
]

cursor.executemany(
    """
    INSERT INTO users (name, address, email, phone)
    VALUES (?, ?, ?, ?)
    ON CONFLICT(email) DO NOTHING
    """,
    users,
)
conn.commit()

# Orders table and sample order for Mia
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id),
    total_cents INTEGER NOT NULL
)
""")

cursor.execute(
    """
    INSERT INTO orders (user_id, total_cents)
    SELECT id, 2450
    FROM users
    WHERE email = ?
    """,
    ("mia@example.com",),
)
conn.commit()

# Table and Querier
# customers table and queries
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    address TEXT
)
""")
conn.commit()

cursor.execute("SELECT * FROM customers")
print("All customers:", cursor.fetchall())

cursor.execute("SELECT name, address FROM customers")
print("Name & address:", cursor.fetchall())

cursor.execute("SELECT * FROM customers")
print("First customer:", cursor.fetchone())

cursor.execute("SELECT * FROM customers WHERE address = ?", ("Park Lane 38",))
print("Filtered:", cursor.fetchall())

cursor.execute("SELECT * FROM customers ORDER BY name ASC")
print("Sorted ASC:", cursor.fetchall())

cursor.execute("SELECT * FROM customers ORDER BY name DESC")
print("Sorted DESC:", cursor.fetchall())

cursor.execute("DELETE FROM customers WHERE address = ?", ("Mountain 21",))
conn.commit()

conn.close()

#Resolving above issues and combining all code into a single script

import sqlite3

conn = sqlite3.connect("example.db")
conn.execute("PRAGMA foreign_keys = ON")
cursor = conn.cursor()

# Users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    address TEXT,
    email TEXT UNIQUE,
    phone TEXT
)
""")

users = [
    ("Mia Chen", "Albany, Auckland", "mia@example.com", "0211234567"),
    ("Noah Patel", "Takapuna, Auckland", "noah@example.com", "0212345678"),
    ("Ava Wilson", "Glenfield, Auckland", "ava@example.com", "0213456789"),
    ("Leo Martin", "Browns Bay, Auckland", "leo@example.com", "0214567890"),
]

cursor.executemany(
    """
    INSERT INTO users (name, address, email, phone)
    VALUES (?, ?, ?, ?)
    ON CONFLICT(email) DO NOTHING
    """,
    users,
)
conn.commit()

# Orders table and sample order for Mia
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id),
    total_cents INTEGER NOT NULL
)
""")

cursor.execute(
    """
    INSERT INTO orders (user_id, total_cents)
    SELECT id, 2450
    FROM users
    WHERE email = ?
    """,
    ("mia@example.com",),
)
conn.commit()

# Customers table and queries
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    address TEXT
)
""")
conn.commit()

cursor.execute("SELECT * FROM customers")
print("All customers:", cursor.fetchall())

cursor.execute("SELECT name, address FROM customers")
print("Name & address:", cursor.fetchall())

cursor.execute("SELECT * FROM customers")
print("First customer:", cursor.fetchone())

cursor.execute("SELECT * FROM customers WHERE address = ?", ("Park Lane 38",))
print("Filtered:", cursor.fetchall())

cursor.execute("SELECT * FROM customers ORDER BY name ASC")
print("Sorted ASC:", cursor.fetchall())

cursor.execute("SELECT * FROM customers ORDER BY name DESC")
print("Sorted DESC:", cursor.fetchall())

cursor.execute("DELETE FROM customers WHERE address = ?", ("Mountain 21",))
conn.commit()

conn.close()




#Assignment 3 - SQLite Database Operations
import sqlite3
 
# Connect to database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()
 
 
# Create student table
def create_table():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            address TEXT NOT NULL,
            age INTEGER NOT NULL
        )
    """)
    conn.commit()
    print("Student table created successfully!")
 
 
#Add student
 
def add_student(student_id, name, address, age):
    cursor.execute("""
        INSERT INTO students (id, name, address, age)
        VALUES (?, ?, ?, ?)
    """, (student_id, name, address, age))
 
    conn.commit()
    print("Student added successfully!")
 
 
#Update student
 
def update_student(student_id, name, address, age):
    cursor.execute("""
        UPDATE students
        SET name = ?, address = ?, age = ?
        WHERE id = ?
    """, (name, address, age, student_id))
 
    conn.commit()
 
    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found!")
 
 
#Delete student
 
def delete_student(student_id):
    cursor.execute("""
        DELETE FROM students
        WHERE id = ?
    """, (student_id,))
 
    conn.commit()
 
    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")
 
 
# #Search student
 
def search_student(student_id):
    cursor.execute("""
        SELECT * FROM students
        WHERE id = ?
    """, (student_id,))
 
    student = cursor.fetchone()
 
    if student:
        print("\nStudent Details:")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Address:", student[2])
        print("Age:", student[3])
    else:
        print("Student not found!")
 
 
# Test each function individually
 
if __name__ == "__main__":
 
    create_table()
 
    print("\n--- TEST ADD STUDENT ---")
    add_student(2, "Kushal Baral", "Nelson Street, Auckland, New Zealand", 24)
 
    print("\n--- TEST SEARCH STUDENT ---")
    search_student(1)
 
    print("\n--- TEST UPDATE STUDENT ---")
    update_student(2, "Darshan Bhusal", "Butwal, Nepal", 25)
 
    print("\n--- TEST SEARCH AFTER UPDATE ---")
    search_student(1)
 
    print("\n--- TEST DELETE STUDENT ---")
    # delete_student(1)
 
    print("\n--- TEST SEARCH AFTER DELETE ---")
    search_student(2)
 
    # Close database connection
    conn.close()
 