
import calendar
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

import streamlit as st

from modules.db_utils import read_query, execute_query


def money(value):
    return Decimal(str(value)).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )


def calculate_payroll(
    basic,
    hra,
    allowances,
    deductions,
    working_days,
    payable_days
):
    if working_days <= 0 or not 0 <= payable_days <= working_days:
        raise ValueError(
            "Payable days must be between zero and working days."
        )

    full_gross = money(
        Decimal(str(basic))
        + Decimal(str(hra))
        + Decimal(str(allowances))
    )

    gross = money(
        full_gross * Decimal(payable_days) / Decimal(working_days)
    )

    deduction = money(deductions)

    if deduction < 0 or deduction > gross:
        raise ValueError(
            "Deductions must be non-negative and cannot exceed gross salary."
        )

    net = money(gross - deduction)

    return gross, deduction, net


def show_payroll():
    st.header("Payroll Processing")

    # Fetch active employees and their salary structures
    employees = read_query("""
        SELECT
            e.employee_id,
            e.employee_code,
            e.employee_name,
            s.basic_salary,
            s.hra,
            s.other_allowances
        FROM employees e
        JOIN salary_structure s
            ON e.employee_id = s.employee_id
        WHERE e.employment_status = 'Active'
        ORDER BY e.employee_name
    """)

    if employees.empty:
        st.info("No active employees with salary structures found.")
        return

    choices = {
        f"{r.employee_code} - {r.employee_name}": r
        for r in employees.itertuples()
    }

    # Payroll input form
    with st.form("payroll_form"):

        person = st.selectbox("Employee", list(choices))
        selected = choices[person]

        c1, c2 = st.columns(2)

        month = c1.selectbox(
            "Payroll month",
            list(range(1, 13)),
            index=date.today().month - 1,
            format_func=lambda m: calendar.month_name[m]
        )

        year = c2.number_input(
            "Payroll year",
            min_value=2020,
            max_value=2100,
            value=date.today().year
        )

        working = st.number_input(
            "Working days",
            min_value=1,
            max_value=31,
            value=22
        )

        payable = st.number_input(
            "Payable days",
            min_value=0,
            max_value=31,
            value=22
        )

        deduction = st.number_input(
            "Total deductions (₹)",
            min_value=0.0,
            value=0.0,
            step=100.0
        )

        submitted = st.form_submit_button(
            "Calculate and save draft"
        )

        if submitted:
            try:
                if payable > working:
                    raise ValueError(
                        "Payable days cannot exceed working days."
                    )

                # Check whether payroll already exists
                existing = read_query("""
                    SELECT payroll_id
                    FROM payroll
                    WHERE employee_id = %s
                      AND payroll_month = %s
                      AND payroll_year = %s
                """, (
                    int(selected.employee_id),
                    int(month),
                    int(year)
                ))

                if not existing.empty:
                    st.warning(
                        "Payroll already exists for this employee "
                        "and selected month. No duplicate was saved."
                    )

                else:
                    # Calculate salary
                    gross, total_deduction, net = calculate_payroll(
                        selected.basic_salary,
                        selected.hra,
                        selected.other_allowances,
                        deduction,
                        int(working),
                        int(payable)
                    )

                    # Save payroll draft
                    execute_query("""
                        INSERT INTO payroll (
                            employee_id,
                            payroll_month,
                            payroll_year,
                            working_days,
                            payable_days,
                            gross_salary,
                            total_deductions,
                            net_salary,
                            payroll_status
                        )
                        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,'Draft')
                    """, (
                        int(selected.employee_id),
                        int(month),
                        int(year),
                        int(working),
                        int(payable),
                        str(gross),
                        str(total_deduction),
                        str(net)
                    ))

                    st.success(
                        f"Draft saved successfully! "
                        f"Gross: ₹{gross:,.2f} | "
                        f"Net: ₹{net:,.2f}"
                    )

                    st.rerun()

            except Exception as exc:
                st.error(f"Payroll was not saved: {exc}")

    # Payroll register
    st.subheader("Payroll Register")

    records = read_query("""
        SELECT
            p.payroll_id,
            e.employee_code,
            e.employee_name,
            p.payroll_month,
            p.payroll_year,
            p.gross_salary,
            p.total_deductions,
            p.net_salary,
            p.payroll_status
        FROM payroll p
        JOIN employees e
            ON e.employee_id = p.employee_id
        ORDER BY
            p.payroll_year DESC,
            p.payroll_month DESC,
            p.payroll_id DESC
    """)

    st.dataframe(
        records,
        use_container_width=True,
        hide_index=True
    )

    if not records.empty:
        st.caption(
            "Payroll entries are saved as Draft. "
            "Approval and statutory payroll rules are intentionally "
            "outside this starter version."
        )
