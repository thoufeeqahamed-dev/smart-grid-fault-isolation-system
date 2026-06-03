import networkx as nx
import matplotlib.pyplot as plt

def draw_grid(network):

    G = nx.Graph()

    # Add poles as nodes
    for pole in network.poles:
        G.add_node(f"P{pole.id}")

    # Connect poles
    for i in range(len(network.poles) - 1):
        G.add_edge(f"P{i+1}", f"P{i+2}")

    colors = []

    for pole in network.poles:

        if pole.breaker_open:
            colors.append("yellow")

        elif pole.fault:
            colors.append("red")

        elif pole.has_power:
            colors.append("green")

        else:
            colors.append("gray")

    plt.figure(figsize=(10,4))

    nx.draw(
        G,
        with_labels=True,
        node_color=colors,
        node_size=3000,
        font_size=12
    )

    plt.title("Smart Grid Fault Isolation System")

    plt.show()