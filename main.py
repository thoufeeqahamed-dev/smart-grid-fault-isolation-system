from network import Network
from visualizer import draw_grid

grid = Network(9)

print("BEFORE FAULT")
grid.show_network()

grid.create_fault(6)

fault_location = grid.scan_for_faults()

print("\nFault Location:", fault_location)

grid.isolate_fault(fault_location)

print("\nAFTER FAULT")
grid.show_network()
draw_grid(grid)