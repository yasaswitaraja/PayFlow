import streamlit as st
from modules.db_utils import read_query

def show_dashboard():
    st.header("Business Overview")
    summary = read_query("""
        SELECT
          (SELECT COUNT(*) FROM employees WHERE employment_status='Active') AS active_employees,
          (SELECT COUNT(*) FROM departments) AS departments,
          (SELECT COALESCE(SUM(net_salary),0) FROM payroll
             WHERE payroll_status IN ('Processed','Approved')) AS payroll_total,
          (SELECT COUNT(*) FROM payroll WHERE payroll_status='Draft') AS draft_payrolls
    """)
    row = summary.iloc[0]
    a,b,c,d = st.columns(4)
    a.metric("Active employees", int(row.active_employees))
    b.metric("Departments", int(row.departments))
    c.metric("Processed payroll total", f"₹{row.payroll_total:,.2f}")
    d.metric("Draft payrolls", int(row.draft_payrolls))
    st.subheader("Recent employees")
    st.dataframe(read_query("""
        SELECT e.employee_code, e.employee_name, e.job_title,
               d.department_name, e.employment_status
        FROM employees e LEFT JOIN departments d
          ON e.department_id=d.department_id
        ORDER BY e.employee_id DESC LIMIT 10
    """), use_container_width=True, hide_index=True)
