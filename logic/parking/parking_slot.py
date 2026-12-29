class parking_slot:
    slot_id : int
    vechile_type : str
    is_occupied : bool

    def __init__(self, id : int, vechile : str):
        self.slot_id = id
        self.vechile_type = vechile
        self.is_occupied = False
    
    def get_is_occupied(self) -> bool:
        return self.is_occupied
    
    def occupy(self, veh_type : str) -> bool:
        if self.vechile_type == veh_type:
            self.is_occupied = True
            return True
        return False
    
    def vacate(self):
        if not self.is_occupied:
            raise Exception("Not occupied")
        else:
            self.is_occupied = False