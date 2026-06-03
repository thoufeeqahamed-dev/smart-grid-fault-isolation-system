from pole import Pole

class Network:

    def __init__(self, num_poles):
        self.poles = []

        for i in range(num_poles):
            self.poles.append(Pole(i + 1))

    def show_network(self):
        print("\nSMART GRID STATUS\n")

        for pole in self.poles:
            pole.display()

    def create_fault(self, pole_number):

        for i in range(pole_number - 1, len(self.poles)):

            self.poles[i].fault = True
            self.poles[i].has_power = False
            self.poles[i].voltage = 0
            self.poles[i].current = 0
    def scan_for_faults(self):

        print("Scanning for faults...")

        for pole in self.poles:

            if pole.detect_fault():

                print(f"\nFAULT DETECTED AT POLE {pole.id}")

                return pole.id

        return None
    def isolate_fault(self, fault_location):

        if fault_location is None:
            return

        previous_pole = self.poles[fault_location - 2]

        previous_pole.open_breaker()

        print(
            f"\nBreaker opened at Pole "
            f"{previous_pole.id}"
        )