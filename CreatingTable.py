
import sqlite3

# Connect to database

conn = sqlite3.connect("school.db")

print("Database connected!")

# Create table with constraints

conn.execute("""

CREATE TABLE CLASS_101 (

SNO INTEGER PRIMARY KEY,

Roll_No INTEGER NOT NULL,

Name TEXT NOT NULL,

Age INTEGER DEFAULT 15,

Gender TEXT NOT NULL

)

""")

print("Table created!")

# Insert records

conn.execute("""

INSERT INTO CLASS_101

(SNO, Roll_No, Name, Age, Gender)

VALUES

(1, 1, 'Harry Potter', 14, 'Male')

""")

conn.execute("""

INSERT INTO CLASS_101

(SNO, Roll_No, Name, Age, Gender)

VALUES

(2, 2, 'Hermione Granger', 14, 'Female')

""")

conn.execute("""

INSERT INTO CLASS_101

(SNO, Roll_No, Name, Age, Gender)

VALUES

(3, 3, 'Ron Weasley', 14, 'Male')

""")

# Save changes

conn.commit()

print("Records inserted!")

# Display records

data = conn.execute("SELECT * FROM CLASS_101")

print("\nStudent Records:")

for row in data:
    print(row)

# Close database

conn.close()