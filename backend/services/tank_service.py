from repository.tank_repository import TankRepository
from schemas.tank_schema import TankCreate
from models.tank_model import Tank
class TankService :
    def __init__(self, repo: TankRepository) :
        self.repo = repo
        
    def create_tank(self, schema: TankCreate) -> Tank :
        tank = self.create_to_tank(schema)
        return self.repo.create_tank(tank)
    
    def get_tank(self, id: int) -> Tank :
        return self.repo.get_tank(id)
    
    def update_liters(self, id: int, liters: int) -> Tank :
        return self.repo.update_liters(liters)
    
    
    def create_to_tank(schema: TankCreate) -> Tank :
        return Tank(
            address = schema.address,
            max_liters = schema.max_liters,
            liters = schema.liters,
            pressure = schema.pressure,
            pumps = schema.pumps,
            active = True
        )