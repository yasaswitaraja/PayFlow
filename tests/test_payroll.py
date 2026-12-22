from decimal import Decimal
import pytest
from modules.payroll import calculate_payroll

def test_full_month_payroll():
    gross, deductions, net = calculate_payroll(30000, 12000, 5000, 3000, 22, 22)
    assert gross == Decimal("47000.00")
    assert deductions == Decimal("3000.00")
    assert net == Decimal("44000.00")

def test_prorated_payroll():
    gross, deductions, net = calculate_payroll(30000, 12000, 5000, 0, 22, 11)
    assert gross == Decimal("23500.00")
    assert net == Decimal("23500.00")

def test_invalid_working_days():
    with pytest.raises(ValueError):
        calculate_payroll(30000, 10000, 0, 0, 0, 0)

def test_deductions_cannot_exceed_gross():
    with pytest.raises(ValueError):
        calculate_payroll(30000, 10000, 0, 50000, 22, 22)
