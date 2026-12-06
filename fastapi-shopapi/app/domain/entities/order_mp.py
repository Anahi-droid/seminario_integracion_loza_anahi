from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from app.domain.entities.department import Department

IESS_EMPLOYEE_RATE = Decimal("0.0945")


@dataclass
class Employee:
    id: int | None
    full_name: str
    salary: Decimal
    department_id: int
    position: str = ""
    vacation_days: int = 0
    is_active: bool = True
    photo: str | None = None
    department: Department | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    @property
    def net_salary(self) -> float:
        """Regla de negocio: aporte personal al IESS del 9,45 % descontado del salario base."""
        return float(round(self.salary * (1 - IESS_EMPLOYEE_RATE), 2))

    @property
    def has_vacation_days(self) -> bool:
        return self.vacation_days > 0