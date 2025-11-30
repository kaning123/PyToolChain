class SlotUnavailableError(Exception):
    def __init__(self, slot_name):
        self.slot_name = slot_name
        super().__init__(f"Slot {slot_name} is not available.")
