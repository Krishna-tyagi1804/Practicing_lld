from datetime import datetime
from vehicle.vehicles import vehicle

class ticket:
    id : int
    arrival_time : datetime
    departure_time : datetime
    cost : float
    
    def __int__(self, id : int):
        self.id = id
    
    def entry(self):
        self.arrival_time = datetime.now()
        
    def exit(self):
        self.departure_time = datetime.now()
    
    def toat_cost(self, user_vehicle : vehicle) -> float:
        return user_vehicle.cost * (self.departure_time - self.arrival_time).total_seconds() / 3600
    