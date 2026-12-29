from Practicing_lld.logic.parking.parking_slot import parking_slot
class parking_level:
    levelid : int
    avaliable_slots : list[parking_slot]
    
    def __int__(self, id : int, slots : list[parking_slot]):
        self.levelid = id
        self.avaliable_slots = slots
    
    def find_avaliable_slot(self):
        for slot in self.avaliable_slots:
            if not slot.is_occupied:
                return slot