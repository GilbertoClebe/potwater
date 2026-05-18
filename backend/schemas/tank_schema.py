from pydantic import BaseModel, ConfigDict, Field
from models.pump_model import Pump
from typing import List, Optional

class TankResponse(BaseModel) :
    max_liters: int
    liters: int = Field(gt=0)
    pressure: int
    pumps: List["Pump"]
    active: bool
    
    model_config = ConfigDict(from_attributes=True)
    
class TankCreate(BaseModel) :
    address: str
    max_liters: int
    liters: Optional[int] = Field(gt=0) | None
    pressure: Optional[int] = None
    pumps: Optional[List["Pump"]] = None
    