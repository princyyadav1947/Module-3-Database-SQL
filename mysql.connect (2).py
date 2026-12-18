
#establish the connection


import mysql.connector
conn=mysql.connector.connect(
    host='localhost',
    user='root',
    password='root',
    database='Pythonconnet'
)
if conn.is_connected():
    print("MySQL is Connected successfully!")

cur=conn. cursor()
cur. execute("create database Pythonconnect")
print("Database created successfully!")

cur=conn.cursor()

print("Connected to Pythonconnect database!")

query="""
create table Students(
id int primary key auto_increment,
name varchar(50),
age int,
course varchar(50),
phone varchar(15),
city varchar(50)

)

"""
cur.execute(query)
print("Table created successfully!")

query=("""
insert into Students (name, age, course, phone, city)
values(%s,%s, Xs,%s,Xs)
""")


values=[
("Rahul",20, "AIPA",9865326598, "Allahabad"),
("Raj",19, "CSA",8547326598, "Lucknow"),
("Vivek",23, "COPA",7412589630, "Varanasi"),
("Ankit",21, "OM",4569871230, "Kanpur")

]

values=("Rahul",20, "AIPA",9865326598, "Allahabad")

cur.execute(query,values)
conn.commit()
print("Data inserted successfully!")
cur.close()
conn.close()

cur.executemany(query,values)
conn.commit()
print("Data inserted successfully!")


cur.execute("select * from Students")
rec=cur.fetchall()


for std in rec:
    print(std)

query="""

"""

for row in rows:
    print(row)

cur.execute(
    """
    update students 
    set city= %s
    where id = %s
    """,
    ("Mumbai",3))

conn.commit()
print("Updated !")

cur.close()
conn.close()

query="""

"""

cur.execute(
    """
    update students 
    set course = %s
    where id = %s
    """,
    ("FDT",2))

conn.commit()
print("Updated !")

cur.execute(
    "delete from Students where id = %s",
    (3,)
)

conn.commit()
print("Deleted !")

cur.close()
conn.close()

