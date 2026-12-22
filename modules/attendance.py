import streamlit as st
from modules.db_utils import read_query, execute_query

def show_attendance():
    st.header("Attendance Management")
    employees = read_query("SELECT employee_id, employee_code, employee_name FROM employees WHERE employment_status='Active' ORDER BY employee_name")
    if employees.empty:
        st.info("Add an active employee first.")
        return
    choices = {f"{r.employee_code} — {r.employee_name}": int(r.employee_id) for r in employees.itertuples()}
    with st.form("attendance_form"):
        person = st.selectbox("Employee", list(choices))
        day = st.date_input("Attendance date")
        status = st.selectbox("Status", ["Present","Absent","Leave","Holiday"])
        submitted = st.form_submit_button("Save attendance")
        if submitted:
            try:
                execute_query("""INSERT INTO attendance (employee_id,attendance_date,attendance_status)
                    VALUES (%s,%s,%s)
                    ON DUPLICATE KEY UPDATE attendance_status=VALUES(attendance_status)""",
                    (choices[person],day,status))
                st.success("Attendance saved.")
                st.rerun()
            except Exception as exc:
                st.error(f"Could not save attendance: {exc}")
    st.subheader("Attendance records")
    st.dataframe(read_query("""
        SELECT a.attendance_date,e.employee_code,e.employee_name,a.attendance_status
        FROM attendance a JOIN employees e ON e.employee_id=a.employee_id
        ORDER BY a.attendance_date DESC LIMIT 200
    """), use_container_width=True, hide_index=True)
