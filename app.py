import streamlit as st
from database.connection import get_connection
from modules.dashboard import show_dashboard
from modules.employees import show_employees
from modules.attendance import show_attendance
from modules.payroll import show_payroll
from modules.analytics import show_analytics
from modules.validation import show_validation

st.set_page_config(page_title="PayFlow | Payroll & HR", page_icon="💼", layout="wide")

st.title("PayFlow")
st.caption("Smart Payroll & HR Analytics Platform | Portfolio demonstration")

with st.sidebar:
    st.header("PayFlow")
    page = st.radio("Navigation", [
        "Dashboard", "Employees", "Attendance", "Payroll",
        "HR Analytics", "Data Validation"
    ])
    st.divider()
    st.caption("Demo application — use fictional employee data only.")

try:
    conn = get_connection()
    conn.close()
    st.sidebar.success("MySQL connected")
except Exception as exc:
    st.sidebar.error("MySQL connection failed")
    st.error("Could not connect to MySQL. Check your .env settings and make sure MySQL Server is running.")
    st.code(str(exc))
    st.stop()

if page == "Dashboard":
    show_dashboard()
elif page == "Employees":
    show_employees()
elif page == "Attendance":
    show_attendance()
elif page == "Payroll":
    show_payroll()
elif page == "HR Analytics":
    show_analytics()
elif page == "Data Validation":
    show_validation()
