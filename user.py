from dataclasses import dataclass

@dataclass
class User:
    """Покупатель или администратор."""
    id: int
    name: str
    email: str
    phone: str
    role: str = "client"
