from Practicing_lld.logic.parking.parking_level import parking_level, parking_slot
class parking_lot:
    lotid : int
    parking_levels : list[parking_level]
    
    def __int__(self, id : int, levels : list[parking_level]):
        self.lotid = id
        self.parking_levels = levels
        
    def allot_space(self, veh : str):
        for level in self.parking_levels:
            slot = level.find_avaliable_slot()
            if slot is not None:
                slot.occupy(veh_type=veh)
    
    def vacate_space(self, slot : parking_slot):
        slot.vacate()