import streamlit as st
from modules.db_utils import read_query, execute_query

def show_employees():
    st.header("Employee Management")
    with st.expander("Add employee", expanded=False):
        depts = read_query("SELECT department_id, department_name FROM departments ORDER BY department_name")
        options = {r.department_name: int(r.department_id) for r in depts.itertuples()}
        with st.form("add_employee"):
            c1,c2 = st.columns(2)
            code = c1.text_input("Employee code", placeholder="PF1006")
            name = c2.text_input("Full name")
            email = c1.text_input("Email")
            title = c2.text_input("Job title")
            dept = st.selectbox("Department", list(options))
            joining = st.date_input("Joining date")
            submitted = st.form_submit_button("Save employee")
            if submitted:
                if not all([code.strip(), name.strip(), email.strip(), title.strip()]):
                    st.error("Please complete all required fields.")
                else:
                    try:
                        execute_query("""INSERT INTO employees
                          (employee_code,employee_name,email,department_id,job_title,joining_date)
                          VALUES (%s,%s,%s,%s,%s,%s)""",
                          (code.strip(),name.strip(),email.strip(),options[dept],title.strip(),joining))
                        st.success("Employee added successfully.")
                        st.rerun()
                    except Exception as exc:
                        st.error(f"Could not save employee: {exc}")
    search = st.text_input("Search by name, code or email")
    data = read_query("""
        SELECT e.employee_id, e.employee_code, e.employee_name, e.email,
               d.department_name, e.job_title, e.joining_date, e.employment_status
        FROM employees e LEFT JOIN departments d ON e.department_id=d.department_id
        WHERE e.employee_name LIKE %s OR e.employee_code LIKE %s OR e.email LIKE %s
        ORDER BY e.employee_id
    """, (f"%{search}%",f"%{search}%",f"%{search}%"))
    st.dataframe(data, use_container_width=True, hide_index=True)
    st.caption("Employee records use fictional sample data. Editing/deactivation workflows can be added in the next iteration.")
