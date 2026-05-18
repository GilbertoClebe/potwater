from sqlalchemy.orm import Mapped, mapped_column
from models.pump_model import Pump
from typing import List

class Tank :
    __tablename__ = "tank"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    address: Mapped[str] = mapped_column()
    max_liters: Mapped[int] = mapped_column()
    liters: Mapped[int] = mapped_column()
    pressure: Mapped[int] = mapped_column()
    pumps: Mapped[List[Pump]] = mapped_column()
    active: Mapped[str] = mapped_column()