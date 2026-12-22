# PayFlow – Smart Payroll & HR Analytics Platform
 
**A Data-Driven Payroll and Human Resource Management Dashboard built with Python, Streamlit, MySQL, and Plotly.**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-red?logo=streamlit)](https://payflow-analytics.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-red?logo=streamlit)](https://streamlit.io/)
[![MySQL](https://img.shields.io/badge/Database-MySQL-blue?logo=mysql)](https://www.mysql.com/)
[![Status](https://img.shields.io/badge/Status-Deployed-success)](https://payflow-analytics.streamlit.app/)
  
## Live Application
 
**Explore PayFlow:** https://payflow-analytics.streamlit.app/

*Note: This is a portfolio demonstration using fictional employee data. It is not intended for production payroll processing.*
  
---  
 
## Overview

PayFlow is a Smart Payroll and HR Analytics Platform designed to simplify employee data management, attendance tracking, payroll operations, and HR reporting through a centralized dashboard.

The application combines Python-based business logic with a MySQL relational database and interactive visualizations to demonstrate how HR operations can be managed using data-driven workflows.

It focuses on practical business processes such as employee record management, attendance monitoring, payroll calculations, and workforce analytics.
 
## Key Features

### 1. HR Dashboard
- Centralized overview of HR operations.
- Employee and payroll summaries.
- Interactive charts and visual insights.
- Quick access to important workforce information. 

### 2. Employee Management
- View and manage employee records.
- Organize employee information by department.
- Retrieve employee details from the MySQL database.

### 3. Attendance Management
- Track employee attendance records.
- Monitor attendance patterns.
- Analyze workforce attendance information.

### 4. Payroll Management
- Calculate payroll based on stored salary information.
- View payroll records by employee and pay period.
- Maintain payroll information in MySQL.
- Prevent duplicate payroll entries for the same employee and pay period.

### 5. HR Analytics
- Analyze employee and department information.
- Explore attendance and payroll trends.
- Generate interactive visualizations using Plotly.

### 6. Data Validation
- Upload CSV files for validation.
- Identify missing or invalid data.
- Support more reliable data handling.
 
---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive web application |
| MySQL | Relational database management |
| Pandas | Data processing and analysis |
| Plotly | Interactive charts and visualizations |
| mysql-connector-python | MySQL connectivity |
| python-dotenv | Environment variable management |

## Architecture

```text
              User
               |
               v
       Streamlit Interface
               |
               v
       Python Application
               |
       +-------+--------+
       |       |        |
       v       v        v
   Employees Attendance Payroll
       |       |        |
       +-------+--------+
               |
               v
        MySQL Database
               |
               v
       HR Analytics
               |
               v
       Plotly Visualizations
```

## Database Design

PayFlow uses a relational MySQL database named `payflow_db`.

The database contains the following tables:

| Table | Purpose |
|---|---|
| departments | Department information | 
| employees | Employee records |
| salary_structure | Employee salary details |
| attendance | Attendance records |
| payroll | Payroll transactions |
| deductions | Payroll deduction details |
| audit_logs | Activity tracking records |

## Project Structure

```text
PayFlow/
│
├── database/
│   ├── connection.py
│   ├── schema.sql
│   ├── seed_data.sql
│   └── ca.pem
│
├── modules/
│   ├── analytics.py
│   ├── attendance.py
│   ├── dashboard.py
│   ├── db_utils.py
│   ├── employees.py
│   ├── payroll.py
│   └── validation.py
│
├── tests/
├── utils/
│
├── app.py
├── config.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- MySQL Server
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/yasaswitaraja/PayFlow.git
cd PayFlow
```
 
### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Database Credentials

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=payflow_db
```

Replace the values with your local MySQL configuration.

### 5. Initialize the Database

Create the database and execute the SQL scripts:

```sql
CREATE DATABASE payflow_db;
```

Run the provided `database/schema.sql` and `database/seed_data.sql` scripts using MySQL Workbench or the MySQL command line.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

## Cloud Deployment

The application is deployed using:

- **Streamlit Community Cloud** – Application hosting.
- **Aiven MySQL** – Cloud database hosting.
- **GitHub** – Source code management and version control.

Database credentials are configured through Streamlit Cloud Secrets rather than committed to the repository.

## Learning Outcomes

This project demonstrates practical experience with:

- Building interactive business applications using Python.
- Designing and working with relational databases.
- Writing SQL queries and managing structured data.
- Implementing payroll-related business logic.
- Performing data validation and analysis.
- Creating interactive HR dashboards.
- Managing environment-based configuration.
- Deploying applications with cloud database connectivity.

## Future Enhancements

- Role-based authentication and authorization.
- Employee self-service portal.
- Automated payslip generation.
- Advanced payroll reporting.
- Leave management and approval workflows.
- Enhanced audit tracking.

## Important Disclaimer

PayFlow is an educational portfolio project that uses fictional employee data. Payroll calculations are intended for demonstration purposes only and do not implement all statutory, tax, compliance, or regulatory requirements. It should not be used to process real employee payroll or sensitive personal information.

## Author

**R. Yasaswita**

B.Tech – Artificial Intelligence & Data Science

- GitHub: https://github.com/yasaswitaraja
- LinkedIn: https://linkedin.com/in/yasaswita-raja/

---

*Built to demonstrate the practical application of software development, database management, business workflows, and HR analytics.*
