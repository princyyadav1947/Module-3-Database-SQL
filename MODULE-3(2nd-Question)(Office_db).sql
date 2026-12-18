create database office_db;

use office_db;

create table Departments (
DeptID INT primary key,
DeptName VARCHAR (50),
Location VARCHAR(50)
);


create table Employees ( 
EmpID INT primary key,
EmpName VARCHAR (50),
DeptID INT,
ManagerID INT,
Salary INT
);


create table projects ( 
projectID INT,
ProjectName VARCHAR (50),
DeptID INT
);


create table assignments ( 
EmpID INT,
ProjectID INT,
HoursWorked INT
);


INSERT INTO Departments VALUES
(1, 'HR', 'Delhi'),
(2, 'IT', 'Mumbai'),
(3, 'Finance', 'Lucknow'),
(4, 'Sales', 'Kanpur'),
(5, 'Marketing', 'Jaipur'),
(6, 'Training', 'Prayagraj'),
(7, 'Support', 'Bhopal'),
(8, 'Research', 'Pune');



INSERT INTO Employees VALUES
(1, 'Raj', 1, NULL, 50000),
(2, 'Rani', 1, 1, 35000),
(3, 'Nita', 2, 1, 42000),
(4, 'Ankit', 2, 3, 30000),
(5, 'Priya', 3, 1, 60000),
(6, 'Keenu', 4, 5, 45000),
(7, 'Piya', 5, 5, 38000),
(8, 'Switi', 6, 5, 40000);


INSERT INTO Projects VALUES
(1, 'Website', 1),
(2, 'Software', 2),
(3, 'Accounts', 3),
(4, 'Marketing App', 4),
(5, 'Promotion', 5),
(6, 'Training System', 6),
(7, 'Customer Care', 7),
(8, 'Research App', 8);


INSERT INTO Assignments VALUES
(1, 1, 20),
(2, 2, 15),
(3, 3, 25),
(4, 4, 10),
(5, 5, 30),
(6, 6, 18),
(7, 7, 12),
(1, 8, 22);


SELECT
Employees.EmpName,
Departments.DeptName,
Projects.ProjectName,
Assignments.HoursWorked
FROM Employees
INNER JOIN Departments
ON Employees.DeptID = Departments.DeptID
INNER JOIN Assignments
ON Employees.EmpID = Assignments.EmpID
INNER JOIN Projects
ON Assignments.ProjectID = Projects.ProjectID;



SELECT Employees.EmpName
FROM Employees
LEFT JOIN Assignments
ON Employees.EmpID = Assignments.EmpID
WHERE Assignments.ProjectID IS NULL;



SELECT Departments.DeptName
FROM Employees
RIGHT JOIN Departments
ON Employees.DeptID = Departments.DeptID
WHERE Employees.EmpID IS NULL;



SELECT
E.EmpName,
M.EmpName
FROM Employees E
LEFT JOIN Employees M
ON E.ManagerID = M.EmpID;

SELECT
Departments.DeptName,
Locations.Location
FROM Departments
CROSS JOIN Departments AS Locations;


SELECT EmpName, Salary
FROM Employees
WHERE Salary > (
    SELECT AVG(Salary)
    FROM Employees
);



SELECT ProjectID, SUM(HoursWorked)
FROM Assignments
GROUP BY ProjectID
ORDER BY SUM(HoursWorked) DESC
LIMIT 1;






