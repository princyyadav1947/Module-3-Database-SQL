import mysql.connector

connect = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="CollegeManagementDB"
)

# if connect.is_connected():
#     print("MySQL connected successfully")

cur = connect.cursor()

# cur.execute("create database CollegeManagementDB")
# print("Database created successfully!")

# cur=connect.cursor()
# print("Connect to CollegeManagementDB database!")

# 1: Create Students Table

# cur.execute("""
# CREATE TABLE IF NOT EXISTS Students (
#     student_id INT PRIMARY KEY AUTO_INCREMENT,
#     name VARCHAR(100),
#     age INT,
#     gender VARCHAR(10),
#     course VARCHAR(50),
#     mobile VARCHAR(15),
#     email VARCHAR(100),
#     city VARCHAR(50)
# )
# """)

# connect.commit()

# print("Students table created successfully")

# 2: Insert Student Records

# students = [
#     ("Aarav", 20, "Male", "AIPA", "9876500001", "aarav@gmail.com", "Prayagraj"),
#     ("Priya", 19, "Female", "COPA", "9876500002", "priya@gmail.com", "Lucknow"),
#     ("Riya", 21, "Female", "AIPA", "9876500003", "riya@gmail.com", "Prayagraj"),
#     ("Rahul", 22, "Male", "CSA", "9876500004", "rahul@gmail.com", "Varanasi"),
#     ("Anjali", 20, "Female", "COPA", "9876500005", "anjali@gmail.com", "Kanpur"),
#     ("Aman", 23, "Male", "CSA", "9876500006", "aman@gmail.com", "Prayagraj"),
#     ("Neha", 19, "Female", "AIPA", "9876500007", "neha@gmail.com", "Lucknow"),
#     ("Rohan", 24, "Male", "Electronics", "9876500008", "rohan@gmail.com", "Delhi"),
#     ("Pooja", 21, "Female", "Cosmetology", "9876500009", "pooja@gmail.com", "Prayagraj"),
#     ("Karan", 18, "Male", "COPA", "9876500010", "karan@gmail.com", "Kanpur")
# ]

# cur.executemany("""
# INSERT INTO Students
# (name, age, gender, course, mobile, email, city)
# VALUES (%s, %s, %s, %s, %s, %s, %s)
# """, students)

# connect.commit()

# print("10 Student Records Inserted Successfully")

# 3: Create Marks Table

# cur.execute("""
# CREATE TABLE IF NOT EXISTS Marks (
#     marks_id INT PRIMARY KEY AUTO_INCREMENT,
#     student_id INT,
#     subject VARCHAR(50),
#     marks INT,
#     total_marks INT
# )
# """)

# connect.commit()

# print("Marks table created successfully")

# 4: Insert Marks of 10 Students

# marks_data = [
#     (1, "Python", 85, 100),
#     (1, "DBMS", 80, 100),
#     (1, "Computer Fundamentals", 90, 100),
#     (1, "Web Technology", 88, 100),
#     (1, "Artificial Intelligence", 92, 100),

#     (2, "Python", 78, 100),
#     (2, "DBMS", 82, 100),
#     (2, "Computer Fundamentals", 75, 100),
#     (2, "Web Technology", 80, 100),
#     (2, "Artificial Intelligence", 85, 100),

#     (3, "Python", 92, 100),
#     (3, "DBMS", 88, 100),
#     (3, "Computer Fundamentals", 95, 100),
#     (3, "Web Technology", 90, 100),
#     (3, "Artificial Intelligence", 94, 100),

#     (4, "Python", 65, 100),
#     (4, "DBMS", 70, 100),
#     (4, "Computer Fundamentals", 68, 100),
#     (4, "Web Technology", 72, 100),
#     (4, "Artificial Intelligence", 75, 100),

#     (5, "Python", 88, 100),
#     (5, "DBMS", 85, 100),
#     (5, "Computer Fundamentals", 90, 100),
#     (5, "Web Technology", 87, 100),
#     (5, "Artificial Intelligence", 91, 100),

#     (6, "Python", 72, 100),
#     (6, "DBMS", 75, 100),
#     (6, "Computer Fundamentals", 70, 100),
#     (6, "Web Technology", 78, 100),
#     (6, "Artificial Intelligence", 80, 100),

#     (7, "Python", 95, 100),
#     (7, "DBMS", 92, 100),
#     (7, "Computer Fundamentals", 96, 100),
#     (7, "Web Technology", 94, 100),
#     (7, "Artificial Intelligence", 98, 100),

#     (8, "Python", 60, 100),
#     (8, "DBMS", 65, 100),
#     (8, "Computer Fundamentals", 62, 100),
#     (8, "Web Technology", 68, 100),
#     (8, "Artificial Intelligence", 70, 100),

#     (9, "Python", 45, 100),
#     (9, "DBMS", 50, 100),
#     (9, "Computer Fundamentals", 48, 100),
#     (9, "Web Technology", 55, 100),
#     (9, "Artificial Intelligence", 52, 100),

#     (10, "Python", 30, 100),
#     (10, "DBMS", 35, 100),
#     (10, "Computer Fundamentals", 40, 100),
#     (10, "Web Technology", 32, 100),
#     (10, "Artificial Intelligence", 38, 100)
# ]

# cur.executemany("""
# INSERT INTO Marks
# (student_id, subject, marks, total_marks)
# VALUES (%s, %s, %s, %s)
# """, marks_data)

# connect.commit()

# print("All 10 students' marks inserted successfully")

# 5: Display Student Results

# student_id = int(input("Enter Student ID: "))

# cur.execute("""
# SELECT Students.name, Marks.subject,
#        Marks.marks, Marks.total_marks
# FROM Students
# INNER JOIN Marks
# ON Students.student_id = Marks.student_id
# WHERE Students.student_id = %s
# """, (student_id,))

# results = cur.fetchall()

# if results:
#     print("\n--- Student Result ---")
#     print("Student Name:", results[0][0])

#     for row in results:
#         print(row[1], ":", row[2], "/", row[3])
# else:
#     print("No result found!")

# 6: Calculate Total and Percentage

# student_id = int(input("Enter Student ID: "))

# cur.execute("""
# SELECT SUM(marks), SUM(total_marks)
# FROM Marks
# WHERE student_id = %s
# """, (student_id,))

# result = cur.fetchone()

# if result[0] is not None:
#     total = result[0]
#     maximum = result[1]
#     percentage = (total / maximum) * 100

#     print("Total Marks:", total, "/", maximum)
#     print("Percentage:", round(percentage, 2), "%")
# else:
#     print("No marks found!")

# 7: Find Highest Marks

# cur.execute("""
# SELECT Students.name, Marks.subject,
#        Marks.marks, Marks.total_marks
# FROM Students
# INNER JOIN Marks
# ON Students.student_id = Marks.student_id
# ORDER BY (Marks.marks / Marks.total_marks) DESC
# LIMIT 1
# """)

# result = cur.fetchone()

# if result:
#     print("Topper:", result[0])
#     print("Subject:", result[1])
#     print("Highest Marks:", result[2], "/", result[3])

# 8: Pass/Fail Status

# student_id = int(input("Enter Student ID: "))

# cur.execute("""
# SELECT subject, marks, total_marks
# FROM Marks
# WHERE student_id = %s
# """, (student_id,))

# results = cur.fetchall()

# if results:
#     status = "PASS"

#     for row in results:
#         percentage = (row[1] / row[2]) * 100

#         if percentage < 33:
#             status = "FAIL"

#     print("Result Status:", status)
# else:
#     print("No marks found!")

# Step 9: Close Database Connection

cur.close()
connect.close()

print("Database connection closed successfully")