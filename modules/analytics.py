import streamlit as st
import plotly.express as px
from modules.db_utils import read_query

def show_analytics():
    st.header("HR Analytics")
    dept = read_query("""
        SELECT d.department_name,COUNT(e.employee_id) AS employee_count,
               COALESCE(AVG(s.basic_salary+s.hra+s.other_allowances),0) AS average_gross
        FROM departments d
        LEFT JOIN employees e ON e.department_id=d.department_id
        LEFT JOIN salary_structure s ON s.employee_id=e.employee_id
        GROUP BY d.department_id,d.department_name ORDER BY d.department_name
    """)
    left,right = st.columns(2)
    with left:
        st.subheader("Employees by department")
        st.plotly_chart(px.bar(dept,x="department_name",y="employee_count",
                               labels={"department_name":"Department","employee_count":"Employees"}),
                        use_container_width=True)
    with right:
        st.subheader("Average gross salary by department")
        st.plotly_chart(px.bar(dept,x="department_name",y="average_gross",
                               labels={"department_name":"Department","average_gross":"Average gross salary (₹)"}),
                        use_container_width=True)
    st.subheader("Monthly processed payroll")
    monthly = read_query("""
        SELECT CONCAT(payroll_year,'-',LPAD(payroll_month,2,'0')) AS period,
               SUM(net_salary) AS net_payroll
        FROM payroll WHERE payroll_status IN ('Processed','Approved')
        GROUP BY payroll_year,payroll_month ORDER BY payroll_year,payroll_month
    """)
    if monthly.empty:
        st.info("No processed payroll yet. Draft payrolls are excluded from this chart.")
    else:
        st.plotly_chart(px.line(monthly,x="period",y="net_payroll",markers=True,
                                labels={"period":"Month","net_payroll":"Net payroll (₹)"}),
                        use_container_width=True)
    st.dataframe(dept, use_container_width=True, hide_index=True)
