# PayFlow – Smart Payroll & HR Analytics Platform

A portfolio project built with Python, Streamlit, MySQL, Pandas and Plotly. It demonstrates employee record management, attendance tracking, illustrative payroll calculations, HR analytics and CSV data validation.

> **Important:** This is an educational portfolio demonstration, not production payroll software or legal/tax advice. It does not implement statutory Indian payroll rules, tax calculations, bank transfers or production-grade access controls. Use fictional data only.

## Features

- Dashboard with active employee, department and payroll KPIs
- Employee search and employee creation
- Attendance recording with duplicate-date protection
- Draft payroll calculations with attendance prorating
- Duplicate payroll-period prevention through a database unique key
- Department-level workforce and salary analytics
- CSV validation for required columns, duplicate employee codes, email format and joining dates
- Downloadable validation error report
- Unit tests for payroll calculations

## Requirements

- Python 3.10+
- MySQL Server 8.0+
- Optional: MySQL Workbench

## Setup – Windows PowerShell

1. Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install packages:

```powershell
pip install -r requirements.txt
```

3. Create the database and tables. In MySQL Workbench, open and execute `database/schema.sql`, then execute `database/seed_data.sql`.

Alternatively, from a terminal with the MySQL client installed:

```powershell
mysql -u root -p < database/schema.sql
mysql -u root -p < database/seed_data.sql
```

4. Create your local environment file:

```powershell
Copy-Item .env.example .env
```

Edit `.env` and enter your MySQL username and password. Never commit `.env` to GitHub.

5. Start the application:

```powershell
streamlit run app.py
```

## Run tests

```powershell
pytest -q
```

## Sample CSV

A sample import file is provided at `utils/sample_employees.csv`. The department names must already exist in the database.

## Suggested demo flow

1. Open Dashboard and review the seeded employees.
2. Add a fictional employee.
3. Record attendance for that employee.
4. Create a draft payroll entry.
5. Explore HR Analytics.
6. Upload the sample CSV in Data Validation.

## Suggested future enhancements

- Employee editing and deactivation
- Payroll approval workflow and role-based access
- Audit trail UI
- Reconciliation reports
- More robust all-or-nothing CSV imports
- Configurable statutory payroll components
- Secure deployment using managed secrets and a hosted database

## Interview explanation

"I built PayFlow, a payroll and HR analytics application using Python, Streamlit and MySQL. It manages employee records, attendance, draft payroll calculations and workforce reports. I also implemented CSV validation to detect duplicate and incomplete employee records before migration. This helped me practice SQL joins, aggregation, pattern matching, data validation and business-process testing."
