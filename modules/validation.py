import io
import pandas as pd
import streamlit as st
from modules.db_utils import execute_query, read_query

REQUIRED = ["employee_code","employee_name","email","department_name","job_title","joining_date"]

def validate_employee_csv(df):
    errors = []
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        return pd.DataFrame([{"row": "-", "employee_code": "-", "issue": f"Missing columns: {', '.join(missing)}"}])
    seen = set()
    existing = set(read_query("SELECT employee_code FROM employees")["employee_code"].astype(str))
    for idx, row in df.iterrows():
        row_num = idx + 2
        code = str(row["employee_code"]).strip()
        if not code or code.lower() == "nan":
            errors.append({"row":row_num,"employee_code":code,"issue":"Employee code is required"})
        elif code in seen or code in existing:
            errors.append({"row":row_num,"employee_code":code,"issue":"Duplicate employee code"})
        seen.add(code)
        if pd.isna(row["employee_name"]) or not str(row["employee_name"]).strip():
            errors.append({"row":row_num,"employee_code":code,"issue":"Employee name is required"})
        email = str(row["email"]).strip()
        if "@" not in email or "." not in email.split("@")[-1]:
            errors.append({"row":row_num,"employee_code":code,"issue":"Invalid email format"})
        if pd.isna(row["joining_date"]) or pd.isna(pd.to_datetime(row["joining_date"], errors="coerce")):
            errors.append({"row":row_num,"employee_code":code,"issue":"Invalid joining date"})
    return pd.DataFrame(errors, columns=["row","employee_code","issue"])

def show_validation():
    st.header("Employee Data Validation")
    st.write("Upload an employee CSV to check required fields, duplicate employee codes, email formats and dates before migration.")
    st.info("Expected columns: " + ", ".join(REQUIRED))
    upload = st.file_uploader("Upload CSV", type=["csv"])
    if upload:
        try:
            df = pd.read_csv(upload)
            st.subheader("Preview")
            st.dataframe(df.head(20), use_container_width=True, hide_index=True)
            errors = validate_employee_csv(df)
            if errors.empty:
                st.success("No validation errors found.")
                if st.button("Import validated employees"):
                    departments = read_query("SELECT department_id,department_name FROM departments")
                    dept_map = {r.department_name:int(r.department_id) for r in departments.itertuples()}
                    unknown = sorted(set(df["department_name"].dropna().astype(str)) - set(dept_map))
                    if unknown:
                        st.error(f"Unknown departments: {', '.join(unknown)}. Add them before importing.")
                    else:
                        try:
                            for _, r in df.iterrows():
                                execute_query("""INSERT INTO employees
                                    (employee_code,employee_name,email,department_id,job_title,joining_date)
                                    VALUES (%s,%s,%s,%s,%s,%s)""",
                                    (str(r.employee_code).strip(),str(r.employee_name).strip(),
                                     str(r.email).strip(),dept_map[str(r.department_name)],
                                     str(r.job_title).strip(),pd.to_datetime(r.joining_date).date()))
                            st.success(f"Imported {len(df)} employees.")
                        except Exception as exc:
                            st.error(f"Import stopped: {exc}. Check database records before retrying.")
            else:
                st.error(f"Found {len(errors)} validation issue(s). Fix the CSV and upload it again.")
                st.dataframe(errors, use_container_width=True, hide_index=True)
                st.download_button("Download validation report",
                    errors.to_csv(index=False).encode("utf-8"),
                    file_name="payflow_validation_errors.csv",mime="text/csv")
        except Exception as exc:
            st.error(f"Could not read CSV: {exc}")
