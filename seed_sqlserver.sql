USE StudentPortal;
GO

SET IDENTITY_INSERT departments ON;
INSERT INTO departments (department_id, name)
 VALUES (1, N'computer science');
INSERT INTO departments (department_id, name)
 VALUES (2, N'information systems');
SET IDENTITY_INSERT departments OFF;
GO

SET IDENTITY_INSERT students ON;
INSERT INTO students (student_id, student_code, full_name, email, phone, level, department_id, advisor, current_semester)
 VALUES (1, N'20240101', N'Ahmed Mohamed Ali', N'ahmed.ali@uni.edu.eg', N'01012345678', N'Third year', 1, N'DR.Mona Abdelrahman', N'Fall 2026');
INSERT INTO students (student_id, student_code, full_name, email, phone, level, department_id, advisor, current_semester)
 VALUES (2, N'20240102', N'Sara Khaled Ibrahim', N'sara.khaled@uni.edu.eg', N'01123456789', N'Third year', 1, N'DR.Mona Abdelrahman', N'Fall 2026');
INSERT INTO students (student_id, student_code, full_name, email, phone, level, department_id, advisor, current_semester)
 VALUES (3, N'20240203', N'Mahmoud Hassan Fouad', N'mahmoud.hassan@uni.edu.eg', N'01234567890', N'Third year', 2, N'DR.Tarek Saleh', N'Fall 2026');
INSERT INTO students (student_id, student_code, full_name, email, phone, level, department_id, advisor, current_semester)
 VALUES (4, N'20240204', N'Laila Ahmed Mostafa', N'laila.ahmed@uni.edu.eg', N'01512345678', N'Third year', 2, N'DR.Tarek Saleh', N'Fall 2026');
INSERT INTO students (student_id, student_code, full_name, email, phone, level, department_id, advisor, current_semester)
 VALUES (5, N'20240205', N'Nora Mohamed Hassan', N'nora.mohamed@uni.edu.eg', N'01212345678', N'Third year', 2, N'DR.Tarek Saleh', N'Fall 2026');
INSERT INTO students (student_id, student_code, full_name, email, phone, level, department_id, advisor, current_semester)
 VALUES (6, N'20240206', N'Youssef Ali Ahmed', N'youssef.ali@uni.edu.eg', N'01234567880', N'Third year', 2, N'DR.Tarek Saleh', N'Fall 2026');
SET IDENTITY_INSERT students OFF;
GO

SET IDENTITY_INSERT courses ON;
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (1, N'CS101', N'Introduction to Programming', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (2, N'MATH101', N'Calculus', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (3, N'PHY101', N'General Physics', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (4, N'ENG101', N'English Language', 2, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (5, N'HUM101', N'Communication Skills', 2, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (6, N'CS102', N'Object-Oriented Programming', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (7, N'MATH102', N'Linear Algebra', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (8, N'CS103', N'Discrete Structures', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (9, N'STAT101', N'Probability and Statistics', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (10, N'ENG102', N'Technical Writing', 2, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (11, N'CS201', N'Data Structures', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (12, N'CS202', N'Computer Organization', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (13, N'MATH201', N'Differential Equations', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (14, N'CS203', N'Systems Analysis and Design', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (15, N'HUM201', N'Professional Ethics', 2, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (16, N'CS204', N'Algorithm Design', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (17, N'CS205', N'Operating Systems', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (18, N'CS206', N'Computer Networks', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (19, N'MATH202', N'Numerical Methods', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (20, N'CS207', N'Web Programming', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (21, N'CS301', N'Database Systems', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (22, N'CS302', N'Software Engineering', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (23, N'CS303', N'Artificial Intelligence', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (24, N'CS304', N'GUI Programming', 3, 1);
INSERT INTO courses (course_id, course_code, course_name, credits, department_id)
 VALUES (25, N'CS305', N'Information Security', 3, 1);
SET IDENTITY_INSERT courses OFF;
GO

SET IDENTITY_INSERT enrollments ON;
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (1, 1, 1, N'Fall 2024', 1, 79.4, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (2, 1, 2, N'Fall 2024', 1, 74.4, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (3, 1, 3, N'Fall 2024', 1, 88.9, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (4, 1, 4, N'Fall 2024', 1, 72.1, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (5, 1, 5, N'Fall 2024', 1, 85.5, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (6, 1, 6, N'Spring 2025', 2, 80.6, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (7, 1, 7, N'Spring 2025', 2, 71.7, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (8, 1, 8, N'Spring 2025', 2, 84.7, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (9, 1, 9, N'Spring 2025', 2, 71.1, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (10, 1, 10, N'Spring 2025', 2, 82.6, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (11, 1, 11, N'Fall 2025', 3, 72.0, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (12, 1, 12, N'Fall 2025', 3, 72.6, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (13, 1, 13, N'Fall 2025', 3, 82.3, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (14, 1, 14, N'Fall 2025', 3, 94.0, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (15, 1, 15, N'Fall 2025', 3, 73.6, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (16, 1, 16, N'Spring 2026', 4, 76.5, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (17, 1, 17, N'Spring 2026', 4, 88.2, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (18, 1, 18, N'Spring 2026', 4, 97.5, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (19, 1, 19, N'Spring 2026', 4, 86.7, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (20, 1, 20, N'Spring 2026', 4, 81.5, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (21, 1, 21, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (22, 1, 22, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (23, 1, 23, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (24, 1, 24, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (25, 1, 25, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (26, 2, 1, N'Fall 2024', 1, 73.1, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (27, 2, 2, N'Fall 2024', 1, 90.4, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (28, 2, 3, N'Fall 2024', 1, 88.9, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (29, 2, 4, N'Fall 2024', 1, 97.3, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (30, 2, 5, N'Fall 2024', 1, 77.9, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (31, 2, 6, N'Spring 2025', 2, 77.4, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (32, 2, 7, N'Spring 2025', 2, 91.3, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (33, 2, 8, N'Spring 2025', 2, 89.1, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (34, 2, 9, N'Spring 2025', 2, 78.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (35, 2, 10, N'Spring 2025', 2, 89.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (36, 2, 11, N'Fall 2025', 3, 81.5, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (37, 2, 12, N'Fall 2025', 3, 92.5, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (38, 2, 13, N'Fall 2025', 3, 73.4, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (39, 2, 14, N'Fall 2025', 3, 76.5, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (40, 2, 15, N'Fall 2025', 3, 96.1, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (41, 2, 16, N'Spring 2026', 4, 80.4, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (42, 2, 17, N'Spring 2026', 4, 77.6, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (43, 2, 18, N'Spring 2026', 4, 93.3, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (44, 2, 19, N'Spring 2026', 4, 88.3, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (45, 2, 20, N'Spring 2026', 4, 74.3, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (46, 2, 21, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (47, 2, 22, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (48, 2, 23, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (49, 2, 24, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (50, 2, 25, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (51, 3, 1, N'Fall 2024', 1, 74.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (52, 3, 2, N'Fall 2024', 1, 90.0, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (53, 3, 3, N'Fall 2024', 1, 88.4, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (54, 3, 4, N'Fall 2024', 1, 83.9, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (55, 3, 5, N'Fall 2024', 1, 76.3, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (56, 3, 6, N'Spring 2025', 2, 93.0, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (57, 3, 7, N'Spring 2025', 2, 93.4, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (58, 3, 8, N'Spring 2025', 2, 84.9, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (59, 3, 9, N'Spring 2025', 2, 84.6, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (60, 3, 10, N'Spring 2025', 2, 76.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (61, 3, 11, N'Fall 2025', 3, 70.1, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (62, 3, 12, N'Fall 2025', 3, 80.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (63, 3, 13, N'Fall 2025', 3, 87.0, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (64, 3, 14, N'Fall 2025', 3, 72.0, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (65, 3, 15, N'Fall 2025', 3, 93.0, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (66, 3, 16, N'Spring 2026', 4, 76.7, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (67, 3, 17, N'Spring 2026', 4, 76.7, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (68, 3, 18, N'Spring 2026', 4, 71.2, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (69, 3, 19, N'Spring 2026', 4, 98.9, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (70, 3, 20, N'Spring 2026', 4, 91.4, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (71, 3, 21, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (72, 3, 22, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (73, 3, 23, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (74, 3, 24, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (75, 3, 25, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (76, 4, 1, N'Fall 2024', 1, 73.3, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (77, 4, 2, N'Fall 2024', 1, 73.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (78, 4, 3, N'Fall 2024', 1, 87.3, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (79, 4, 4, N'Fall 2024', 1, 75.2, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (80, 4, 5, N'Fall 2024', 1, 73.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (81, 4, 6, N'Spring 2025', 2, 83.5, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (82, 4, 7, N'Spring 2025', 2, 82.1, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (83, 4, 8, N'Spring 2025', 2, 76.2, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (84, 4, 9, N'Spring 2025', 2, 81.4, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (85, 4, 10, N'Spring 2025', 2, 94.4, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (86, 4, 11, N'Fall 2025', 3, 73.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (87, 4, 12, N'Fall 2025', 3, 75.4, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (88, 4, 13, N'Fall 2025', 3, 70.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (89, 4, 14, N'Fall 2025', 3, 77.0, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (90, 4, 15, N'Fall 2025', 3, 72.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (91, 4, 16, N'Spring 2026', 4, 98.6, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (92, 4, 17, N'Spring 2026', 4, 79.1, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (93, 4, 18, N'Spring 2026', 4, 98.7, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (94, 4, 19, N'Spring 2026', 4, 73.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (95, 4, 20, N'Spring 2026', 4, 96.2, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (96, 4, 21, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (97, 4, 22, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (98, 4, 23, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (99, 4, 24, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (100, 4, 25, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (101, 5, 1, N'Fall 2024', 1, 85.9, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (102, 5, 2, N'Fall 2024', 1, 91.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (103, 5, 3, N'Fall 2024', 1, 91.7, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (104, 5, 4, N'Fall 2024', 1, 95.1, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (105, 5, 5, N'Fall 2024', 1, 78.3, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (106, 5, 6, N'Spring 2025', 2, 98.0, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (107, 5, 7, N'Spring 2025', 2, 86.4, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (108, 5, 8, N'Spring 2025', 2, 91.7, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (109, 5, 9, N'Spring 2025', 2, 91.9, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (110, 5, 10, N'Spring 2025', 2, 96.9, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (111, 5, 11, N'Fall 2025', 3, 77.9, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (112, 5, 12, N'Fall 2025', 3, 80.6, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (113, 5, 13, N'Fall 2025', 3, 90.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (114, 5, 14, N'Fall 2025', 3, 87.0, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (115, 5, 15, N'Fall 2025', 3, 91.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (116, 5, 16, N'Spring 2026', 4, 80.6, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (117, 5, 17, N'Spring 2026', 4, 97.7, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (118, 5, 18, N'Spring 2026', 4, 70.3, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (119, 5, 19, N'Spring 2026', 4, 90.9, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (120, 5, 20, N'Spring 2026', 4, 80.9, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (121, 5, 21, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (122, 5, 22, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (123, 5, 23, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (124, 5, 24, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (125, 5, 25, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (126, 6, 1, N'Fall 2024', 1, 88.5, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (127, 6, 2, N'Fall 2024', 1, 70.7, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (128, 6, 3, N'Fall 2024', 1, 78.0, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (129, 6, 4, N'Fall 2024', 1, 76.5, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (130, 6, 5, N'Fall 2024', 1, 91.4, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (131, 6, 6, N'Spring 2025', 2, 89.6, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (132, 6, 7, N'Spring 2025', 2, 95.9, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (133, 6, 8, N'Spring 2025', 2, 72.5, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (134, 6, 9, N'Spring 2025', 2, 82.2, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (135, 6, 10, N'Spring 2025', 2, 70.9, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (136, 6, 11, N'Fall 2025', 3, 76.3, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (137, 6, 12, N'Fall 2025', 3, 84.7, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (138, 6, 13, N'Fall 2025', 3, 70.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (139, 6, 14, N'Fall 2025', 3, 75.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (140, 6, 15, N'Fall 2025', 3, 88.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (141, 6, 16, N'Spring 2026', 4, 85.8, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (142, 6, 17, N'Spring 2026', 4, 76.4, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (143, 6, 18, N'Spring 2026', 4, 87.1, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (144, 6, 19, N'Spring 2026', 4, 93.5, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (145, 6, 20, N'Spring 2026', 4, 70.2, N'completed');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (146, 6, 21, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (147, 6, 22, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (148, 6, 23, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (149, 6, 24, N'Fall 2026', 5, NULL, N'in_progress');
INSERT INTO enrollments (enrollment_id, student_id, course_id, semester, semester_no, score, status)
 VALUES (150, 6, 25, N'Fall 2026', 5, NULL, N'in_progress');
SET IDENTITY_INSERT enrollments OFF;
GO

SET IDENTITY_INSERT exams ON;
INSERT INTO exams (exam_id, course_id, exam_type, exam_date, exam_time, hall)
 VALUES (1, 21, N'Midterm', N'2026-11-13', N'10:00', N'Hall 101');
INSERT INTO exams (exam_id, course_id, exam_type, exam_date, exam_time, hall)
 VALUES (2, 21, N'Final', N'2026-12-30', N'09:00', N'Lab 3');
INSERT INTO exams (exam_id, course_id, exam_type, exam_date, exam_time, hall)
 VALUES (3, 22, N'Midterm', N'2026-11-14', N'10:00', N'Hall 204');
INSERT INTO exams (exam_id, course_id, exam_type, exam_date, exam_time, hall)
 VALUES (4, 22, N'Final', N'2027-01-01', N'12:00', N'Auditorium A');
INSERT INTO exams (exam_id, course_id, exam_type, exam_date, exam_time, hall)
 VALUES (5, 23, N'Midterm', N'2026-11-15', N'10:00', N'Lab 3');
INSERT INTO exams (exam_id, course_id, exam_type, exam_date, exam_time, hall)
 VALUES (6, 23, N'Final', N'2027-01-03', N'09:00', N'Auditorium B');
INSERT INTO exams (exam_id, course_id, exam_type, exam_date, exam_time, hall)
 VALUES (7, 24, N'Midterm', N'2026-11-16', N'10:00', N'Auditorium A');
INSERT INTO exams (exam_id, course_id, exam_type, exam_date, exam_time, hall)
 VALUES (8, 24, N'Final', N'2027-01-05', N'12:00', N'Hall 101');
INSERT INTO exams (exam_id, course_id, exam_type, exam_date, exam_time, hall)
 VALUES (9, 25, N'Midterm', N'2026-11-17', N'10:00', N'Auditorium B');
INSERT INTO exams (exam_id, course_id, exam_type, exam_date, exam_time, hall)
 VALUES (10, 25, N'Final', N'2027-01-07', N'09:00', N'Hall 204');
INSERT INTO exams (exam_id, course_id, exam_type, exam_date, exam_time, hall)
 VALUES (11, 21, N'Practical', N'2026-12-19', N'11:00', N'Lab 3');
INSERT INTO exams (exam_id, course_id, exam_type, exam_date, exam_time, hall)
 VALUES (12, 24, N'Quiz', N'2026-12-14', N'10:30', N'Hall 204');
INSERT INTO exams (exam_id, course_id, exam_type, exam_date, exam_time, hall)
 VALUES (13, 22, N'Quiz', N'2026-12-16', N'13:00', N'Hall 101');
SET IDENTITY_INSERT exams OFF;
GO

SET IDENTITY_INSERT tasks ON;
INSERT INTO tasks (task_id, student_id, course_id, title, due_date, status)
 VALUES (1, 1, 21, N'Submit database design project (ERD)', N'2026-12-13', N'in_progress');
INSERT INTO tasks (task_id, student_id, course_id, title, due_date, status)
 VALUES (2, 1, 24, N'Build the main user interface for the project', N'2026-12-17', N'pending');
INSERT INTO tasks (task_id, student_id, course_id, title, due_date, status)
 VALUES (3, 1, 22, N'Write the SRS requirements document', N'2026-12-15', N'pending');
INSERT INTO tasks (task_id, student_id, course_id, title, due_date, status)
 VALUES (4, 1, 23, N'Solve Assignment 2 questions - Search', N'2026-12-20', N'pending');
INSERT INTO tasks (task_id, student_id, course_id, title, due_date, status)
 VALUES (5, 1, 25, N'Report on types of cyber attacks', N'2026-12-23', N'pending');
INSERT INTO tasks (task_id, student_id, course_id, title, due_date, status)
 VALUES (6, 1, 21, N'Solve the SQL Queries sheet', N'2026-12-06', N'done');
INSERT INTO tasks (task_id, student_id, course_id, title, due_date, status)
 VALUES (7, 1, 22, N'Presentation on Agile', N'2026-12-02', N'done');
INSERT INTO tasks (task_id, student_id, course_id, title, due_date, status)
 VALUES (8, 1, 23, N'Research on neural networks', N'2026-12-26', N'in_progress');
INSERT INTO tasks (task_id, student_id, course_id, title, due_date, status)
 VALUES (9, 2, 21, N'Submit database design project (ERD)', N'2026-12-13', N'pending');
INSERT INTO tasks (task_id, student_id, course_id, title, due_date, status)
 VALUES (10, 2, 24, N'Design the login screen', N'2026-12-18', N'in_progress');
INSERT INTO tasks (task_id, student_id, course_id, title, due_date, status)
 VALUES (11, 3, 25, N'Encryption report', N'2026-12-21', N'pending');
INSERT INTO tasks (task_id, student_id, course_id, title, due_date, status)
 VALUES (12, 3, 22, N'Draw UML diagrams', N'2026-12-16', N'pending');
INSERT INTO tasks (task_id, student_id, course_id, title, due_date, status)
 VALUES (13, 4, 21, N'Solve the SQL Queries sheet', N'2026-12-15', N'pending');
INSERT INTO tasks (task_id, student_id, course_id, title, due_date, status)
 VALUES (14, 4, 23, N'Research on neural networks', N'2026-12-19', N'in_progress');
INSERT INTO tasks (task_id, student_id, course_id, title, due_date, status)
 VALUES (15, 5, 24, N'Design the login screen', N'2026-12-17', N'pending');
INSERT INTO tasks (task_id, student_id, course_id, title, due_date, status)
 VALUES (16, 6, 25, N'Encryption report', N'2026-12-20', N'pending');
SET IDENTITY_INSERT tasks OFF;
GO