class Pole:
    def __init__(self, pole_id):
        self.id = pole_id
        self.voltage = 230
        self.current = 10
        self.has_power = True
        self.fault = False
        self.breaker_open = False

    def display(self):
        print(
            f"Pole {self.id} | "
            f"Voltage: {self.voltage}V | "
            f"Current: {self.current}A | "
            f"Power: {self.has_power} | "
            f"Breaker: {self.breaker_open}"
        )
   
    def detect_fault(self):
        if self.voltage == 0:
            return True

        return False
    def open_breaker(self):
        self.breaker_open = True