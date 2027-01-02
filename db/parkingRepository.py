from logic.parking.parking_lot import parking_lot, parking_slot, parking_level
from typing import TextIO
import json
class ParkingSlotRepository:
    _instance = None
    file : TextIO
    value : dict[str, str]
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super.__new__(cls)
        cls.file = open("data/parkingslots.json", "a+", encoding="utf-8")
        return cls._instance
        
    
    def save_slots(self, slot : parking_slot) -> None:
        self.value = {"Slot_id" : str(slot.slot_id), "Vehicle_type" : slot.vehicle_type, "Is_occupied" : str(slot.is_occupied)}
        json.dump(self.value, self.file, encoencoding="utf-8")