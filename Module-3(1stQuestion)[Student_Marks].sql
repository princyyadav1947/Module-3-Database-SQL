create database student_DB;

use student_DB;

create table StudentMarks (
StudentID INT AUTO_INCREMENT primary key,
StudentName VARCHAR(50),
Subject VARCHAR(50),
Marks INT,
ExamDate date,
Section VARCHAR(15)
);

INSERT INTO StudentMarks
(StudentName, Subject, Marks, ExamDate, Section)
VALUES
('Asha', 'English', 85, '2026-12-01', 'A'),
('Ravi', 'Maths', 38, '2026-12-01', 'A'),
('Deepa', 'Science', 92, '2026-12-02', 'B'),
('Aman', 'English', 67, '2026-12-02', 'A'),
('Jiya', 'Maths', 75, '2026-12-03', 'B'),
('Ankit', 'Science', 36, '2026-12-03', 'A'),
('Meera', 'English', 89, '2026-12-04', 'B'),
('Rahul', 'Maths', 46, '2026-12-04', 'A'),
('Atul', 'Science', 78, '2026-12-05', 'B'),
('Mohan', 'English', 39, '2026-12-05', 'A'),
('Kavita', 'Maths', 95, '2026-12-06', 'B'),
('Arjun', 'Science', 56, '2026-12-06', 'A'),
('Kavya', 'English', NULL, '2026-12-07', 'B'),
('Deepak', 'Maths', 81, '2026-12-07', 'A'),
('Nisha', 'Science', 34, '2026-12-08', 'B'),
('Poonam', 'English', 85, '2026-12-01', 'A');


UPDATE StudentMarks
SET Marks = Marks + 5
WHERE Marks BETWEEN 35 AND 39;



DELETE FROM StudentMarks
Where StudentName = 'Asha'
AND Subject = 'English'
AND Marks = 85
LIMIT 1;


select * from StudentMarks;

select * from StudentMarks
ORDER BY Marks DESC
LIMIT 5;

select * from StudentMarks
where StudentName LIKE 'A%';

select * from StudentMarks
where Marks is NULL;

SELECT
Subject,
ROUND(AVG(Marks), 2) AS AverageMarks,
MAX(Marks) AS HighestMarks,
MIN(Marks) AS LowestMarks
FROM StudentMarks
GROUP BY Subject
HAVING COUNT(Marks) > 0;


SELECT COUNT(*) AS TotalStudents
FROM StudentMarks
WHERE Marks > 75;

SELECT
Marks,
ROUND(Marks) AS RoundedMarks,
CEIL(Marks) AS CeilingMarks,
FLOOR(Marks) AS FloorMarks,
MOD(Marks, 2) AS ModValue
FROM StudentMarks;

SELECT
StudentName,
CAST(Marks AS Decimal(5,2)) AS ConvertedMarks,
DATE_FORMAT(ExamDate, '%d-%m-%Y') AS ExamDate,
MONTHNAME(ExamDate) AS ExamMonth
FROM StudentMarks;

SELECT
StudentName,
Marks,
CASE
    WHEN Marks >= 90 THEN 'A'
    WHEN Marks >= 75 THEN 'B'
    WHEN Marks >= 60 THEN 'C'
    WHEN Marks >= 40 THEN 'D'
    ELSE 'Fail'
END AS Grade
FROM StudentMarks;





