from abc import ABC

class vehicle(ABC):
    veh_id : int
    vehicle_type : str
    cost : float
    
    def __init__(self, id : int, veh_type : str):
        self.veh_id = id
        self.vehicle_type = veh_type
    
    def get_vehicle_id(self) -> int:
        return self.veh_id
    
    def get_vehicle_type(self) -> str:
        return self.vehicle_type
    
class bike(vehicle):
    cost = 10
    def __init__(self, id : int, veh_type : str):
        super().__init__(id, veh_type)

class car(vehicle):
    cost = 20
    def __init__(self, id : int, veh_type : str):
        super().__init__(id, veh_type)
