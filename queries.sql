-- queries.sql  (SQL part 2 of 2: questions the app asks the database)
-- Run after schema_sqlite.sql AND after the tables contain data.
-- Works on SQLite and SQL Server.
-- student_id = 1 is just an example; in the app, use the ID of the logged-in student.

-- 1) Student info with department
SELECT s.student_code, s.full_name, s.level, d.name AS department
FROM students s JOIN departments d ON d.department_id = s.department_id;

-- 2) A student's courses with scores (current courses have a NULL score)
SELECT c.course_code, c.course_name, c.credits, e.semester, e.score
FROM enrollments e JOIN courses c ON c.course_id = e.course_id
WHERE e.student_id = 1 ORDER BY e.semester_no, c.course_code;

-- 3) Earned credit hours per student (a course is passed with a score of 60 or more)
SELECT s.full_name, SUM(c.credits) AS earned_credits
FROM enrollments e
JOIN students s ON s.student_id = e.student_id
JOIN courses  c ON c.course_id  = e.course_id
WHERE e.status = 'completed' AND e.score >= 60
GROUP BY s.full_name;

-- 4) A student's exams in the current semester
SELECT c.course_name, x.exam_type, x.exam_date, x.exam_time, x.hall
FROM exams x JOIN courses c ON c.course_id = x.course_id
WHERE x.course_id IN (SELECT course_id FROM enrollments
                      WHERE student_id = 1 AND status = 'in_progress')
ORDER BY x.exam_date;

-- 5) A student's pending tasks
SELECT t.title, c.course_name, t.due_date, t.status
FROM tasks t JOIN courses c ON c.course_id = t.course_id
WHERE t.student_id = 1 AND t.status <> 'done'
ORDER BY t.due_date;

-- 6) Number of tasks per status
SELECT status, COUNT(*) AS cnt FROM tasks WHERE student_id = 1 GROUP BY status;

-- 7) Transcript: letter grade and points for every course
SELECT semester, course_code, course_name, credits, score, letter, points
FROM v_grades WHERE student_id = 1
ORDER BY semester_no, course_code;

-- 8) Cumulative GPA for every student
SELECT s.full_name,
       SUM(g.credits)                                              AS total_credits,
       ROUND(SUM(g.points * g.credits) * 1.0 / SUM(g.credits), 2)  AS cgpa
FROM v_grades g JOIN students s ON s.student_id = g.student_id
GROUP BY s.student_id, s.full_name;

-- 9) Semester GPA for one student (useful for a chart)
SELECT semester_no, semester,
       SUM(credits)                                             AS semester_credits,
       ROUND(SUM(points * credits) * 1.0 / SUM(credits), 2)     AS semester_gpa
FROM v_grades WHERE student_id = 1
GROUP BY semester_no, semester
ORDER BY semester_no;

-- 10) Insert / Update / Delete examples (uncomment to try)
-- INSERT INTO tasks (student_id, course_id, title, due_date, status)
-- VALUES (1, 21, 'Example new task', '2026-12-30', 'pending');
-- UPDATE tasks SET status = 'done' WHERE title = 'Example new task';
-- DELETE FROM tasks WHERE title = 'Example new task';
