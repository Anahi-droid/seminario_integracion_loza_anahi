from dataclasses import dataclass
from datetime import datetime


@dataclass
class User:
    

    id: int | None
    username: str
    email: str
    hashed_password: str
    first_name: str = ""
    last_name: str = ""
    is_staff: bool = False
    is_active: bool = True
    date_joined: datetime | None = None
    avatar: str | None = None