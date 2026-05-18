from sqlalchemy.orm import Session
from models.tank_model import Tank

class TankRepository:
    def __init__(self, db: Session) :
        self.db = db
        
    def create_tank(self, tank: Tank) -> Tank :
        self.db.add(tank)
        self.db.commit()
        self.db.refresh(tank)
    
    def get_tank(self, id: int) -> Tank :
        return self.db.get(Tank, id)

    def update_liters(self, tank) -> Tank :
        self.db.merge(tank)
        self.db.commit()
        self.db.refresh(tank)
        
    def deactivate_tank(self, id: int) -> None :
        tank = self.db.get(Tank, id)
        tank.active = False
        self.db.merge(tank)
        return None