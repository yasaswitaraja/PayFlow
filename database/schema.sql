CREATE DATABASE IF NOT EXISTS payflow_db
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE payflow_db;

CREATE TABLE IF NOT EXISTS departments (
    department_id INT AUTO_INCREMENT PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS employees (
    employee_id INT AUTO_INCREMENT PRIMARY KEY,
    employee_code VARCHAR(20) NOT NULL UNIQUE,
    employee_name VARCHAR(120) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    department_id INT,
    job_title VARCHAR(100),
    joining_date DATE NOT NULL,
    employment_status ENUM('Active','Inactive') NOT NULL DEFAULT 'Active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_employee_department FOREIGN KEY (department_id)
        REFERENCES departments(department_id)
);

CREATE TABLE IF NOT EXISTS salary_structure (
    salary_id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT NOT NULL UNIQUE,
    basic_salary DECIMAL(12,2) NOT NULL,
    hra DECIMAL(12,2) NOT NULL DEFAULT 0,
    other_allowances DECIMAL(12,2) NOT NULL DEFAULT 0,
    effective_from DATE NOT NULL,
    CONSTRAINT fk_salary_employee FOREIGN KEY (employee_id)
        REFERENCES employees(employee_id),
    CHECK (basic_salary >= 0 AND hra >= 0 AND other_allowances >= 0)
);

CREATE TABLE IF NOT EXISTS attendance (
    attendance_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT NOT NULL,
    attendance_date DATE NOT NULL,
    attendance_status ENUM('Present','Absent','Leave','Holiday') NOT NULL,
    UNIQUE KEY uq_employee_attendance_date (employee_id, attendance_date),
    CONSTRAINT fk_attendance_employee FOREIGN KEY (employee_id)
        REFERENCES employees(employee_id)
);

CREATE TABLE IF NOT EXISTS payroll (
    payroll_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT NOT NULL,
    payroll_month TINYINT NOT NULL,
    payroll_year SMALLINT NOT NULL,
    working_days INT NOT NULL,
    payable_days INT NOT NULL,
    gross_salary DECIMAL(12,2) NOT NULL,
    total_deductions DECIMAL(12,2) NOT NULL DEFAULT 0,
    net_salary DECIMAL(12,2) NOT NULL,
    payroll_status ENUM('Draft','Processed','Approved') NOT NULL DEFAULT 'Draft',
    processed_at TIMESTAMP NULL,
    UNIQUE KEY uq_employee_pay_period (employee_id, payroll_month, payroll_year),
    CONSTRAINT fk_payroll_employee FOREIGN KEY (employee_id)
        REFERENCES employees(employee_id),
    CHECK (payroll_month BETWEEN 1 AND 12),
    CHECK (working_days > 0 AND payable_days BETWEEN 0 AND working_days)
);

CREATE TABLE IF NOT EXISTS deductions (
    deduction_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    payroll_id BIGINT NOT NULL,
    deduction_type VARCHAR(80) NOT NULL,
    amount DECIMAL(12,2) NOT NULL,
    CONSTRAINT fk_deduction_payroll FOREIGN KEY (payroll_id)
        REFERENCES payroll(payroll_id) ON DELETE CASCADE,
    CHECK (amount >= 0)
);

CREATE TABLE IF NOT EXISTS audit_logs (
    audit_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    actor VARCHAR(100) NOT NULL,
    action VARCHAR(100) NOT NULL,
    entity_type VARCHAR(80) NOT NULL,
    entity_id VARCHAR(80),
    details TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_employee_name ON employees(employee_name);
CREATE INDEX idx_payroll_period ON payroll(payroll_year, payroll_month);
CREATE INDEX idx_attendance_date ON attendance(attendance_date);
