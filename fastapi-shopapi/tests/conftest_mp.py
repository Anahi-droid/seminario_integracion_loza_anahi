from decimal import Decimal

from app.domain.entities.employee import Employee
from app.domain.entities.payroll import Payroll, PayrollItem


def test_employee_net_salary():
    employee = Employee(id=1, full_name="Ana Pérez", salary=Decimal("1000.00"), department_id=1)
    assert employee.net_salary == 905.5


def test_employee_has_vacation_days():
    assert Employee(id=1, full_name="A", salary=Decimal("1"), department_id=1, vacation_days=0).has_vacation_days is False
    assert Employee(id=1, full_name="A", salary=Decimal("1"), department_id=1, vacation_days=5).has_vacation_days is True


def test_payroll_recalculate_total_sums_items():
    payroll = Payroll(id=1, user_id=1)
    payroll.items = [
        PayrollItem(id=1, payroll_id=1, employee_id=1, hours_worked=40, hourly_rate=Decimal("10.00")),
        PayrollItem(id=2, payroll_id=1, employee_id=2, hours_worked=10, hourly_rate=Decimal("5.50")),
    ]
    payroll.recalculate_total()
    assert payroll.total == Decimal("455.00")
    assert payroll.num_items == 2


def test_payroll_find_item_by_employee():
    payroll = Payroll(id=1, user_id=1)
    item = PayrollItem(id=1, payroll_id=1, employee_id=42, hours_worked=1, hourly_rate=Decimal("1"))
    payroll.items = [item]
    assert payroll.find_item_by_employee(42) is item
    assert payroll.find_item_by_employee(99) is None


def test_payroll_item_subtotal():
    item = PayrollItem(id=1, payroll_id=1, employee_id=1, hours_worked=3, hourly_rate=Decimal("4.00"))
    assert item.subtotal == 12.0