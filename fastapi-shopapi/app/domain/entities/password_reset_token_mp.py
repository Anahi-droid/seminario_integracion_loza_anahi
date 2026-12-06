from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal

from app.domain.entities.employee import Employee
from app.domain.entities.user import User

PAYROLL_STATUS_CHOICES = ["draft", "approved", "paid", "cancelled"]


@dataclass
class PayrollItem:
    id: int | None
    payroll_id: int | None
    employee_id: int
    hours_worked: int
    hourly_rate: Decimal
    employee: Employee | None = None

    @property
    def subtotal(self) -> float:
        return float(self.hourly_rate) * self.hours_worked


@dataclass
class Payroll:
    id: int | None
    user_id: int  # usuario de RR. HH. que genera la nómina
    status: str = "draft"
    total: Decimal = Decimal("0")
    created_at: datetime | None = None
    updated_at: datetime | None = None
    user: User | None = None
    items: list[PayrollItem] = field(default_factory=list)

    @property
    def num_items(self) -> int:
        return len(self.items)

    def recalculate_total(self) -> None:
        """Regla de negocio: el total SIEMPRE se deriva de los ítems,
        nunca se acepta un total enviado por el cliente."""
        self.total = sum((item.hourly_rate * item.hours_worked for item in self.items), Decimal("0"))

    def find_item_by_employee(self, employee_id: int) -> PayrollItem | None:
        return next((item for item in self.items if item.employee_id == employee_id), None)