USE payflow_db;

INSERT IGNORE INTO departments (department_id, department_name) VALUES
(1,'Engineering'),(2,'Human Resources'),(3,'Finance'),(4,'Operations');

INSERT IGNORE INTO employees
(employee_id, employee_code, employee_name, email, department_id, job_title, joining_date, employment_status)
VALUES
(1,'PF1001','Aarav Mehta','aarav@example.com',1,'Software Engineer','2023-06-12','Active'),
(2,'PF1002','Diya Sharma','diya@example.com',2,'HR Associate','2022-08-01','Active'),
(3,'PF1003','Kabir Rao','kabir@example.com',3,'Finance Analyst','2024-01-15','Active'),
(4,'PF1004','Ananya Iyer','ananya@example.com',1,'Data Analyst','2023-11-20','Active'),
(5,'PF1005','Rohan Das','rohan@example.com',4,'Operations Executive','2021-04-05','Inactive');

INSERT IGNORE INTO salary_structure
(employee_id, basic_salary, hra, other_allowances, effective_from)
VALUES
(1,40000,16000,5000,'2025-04-01'),
(2,32000,12800,4200,'2025-04-01'),
(3,45000,18000,6000,'2025-04-01'),
(4,38000,15200,4800,'2025-04-01'),
(5,30000,12000,3500,'2025-04-01');
