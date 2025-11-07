import heapq
import matplotlib.pyplot as plt
import networkx as nx
import tkinter as tk
from tkinter import messagebox

def dijkstra(graph, start):
    queue = [(0, start)]
    distances = {node: float('inf') for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0

    while queue:
        current_distance, current_node = heapq.heappop(queue)
        if current_distance > distances[current_node]:
            continue
        for neighbor, weight in graph[current_node].items():
            new_distance = current_distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_node
                heapq.heappush(queue, (new_distance, neighbor))
    return distances, previous


def shortest_path(graph, start, end):
    distances, previous = dijkstra(graph, start)
    path = []
    step = end
    while step:
        path.append(step)
        step = previous[step]
    path.reverse()
    return path, distances[end]

def calculate_shortest_path():
    if start_city.get() == "None" or end_city.get() == "None":
        messagebox.showerror("Invalid Input", "Please select both start and end cities.")
        return

    start, end = start_city.get(), end_city.get()
    path, cost = shortest_path(graph, start, end)
    result_label.config(
        text=f"\u2708\uFE0F Shortest Path: {' → '.join(path)}\n  Total Cost: ₹{cost:,}",
        fg="#0B5345"
    )
    visualize_path(path, start, end)


def visualize_path(path, start, end):
    G = nx.DiGraph()
    for node in graph:
        for neighbor, weight in graph[node].items():
            G.add_edge(node, neighbor, weight=weight)

    pos = nx.spring_layout(G, k=0.5)
    plt.figure(figsize=(11, 8))
    nx.draw(
        G, pos, with_labels=True, node_color='#AEDFF7', node_size=2800,
        font_size=10, font_weight='bold', edge_color='#7FB3D5',
        width=1.5, arrows=True
    )
    nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G, 'weight'))
    path_edges = [(path[i], path[i + 1]) for i in range(len(path) - 1)]
    nx.draw_networkx_nodes(G, pos, nodelist=path, node_color='#F06292')
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='#E74C3C', width=3)

    plt.title(
        f"Cheapest Flight Route: {start} → {end}\nTotal Cost: ₹{sum(graph[u][v] for u, v in path_edges):,}",
        color='#1A5276', fontsize=13, fontweight='bold'
    )
    plt.show()


graph = {
    'Delhi': {'Mumbai': 4, 'Ahmedabad': 8, 'Bangalore': 12, 'Hyderabad': 15, 'Chennai': 3, 'Kolkata': 18, 'Kochi': 7, 'Chandigarh': 10},
    'Mumbai': {'Bangalore': 8, 'Hyderabad': 5, 'Delhi': 9, 'Ahmedabad': 14, 'Chennai': 2, 'Kolkata': 11, 'Kochi': 6, 'Chandigarh': 13},
    'Bangalore': {'Hyderabad': 7, 'Kolkata': 4, 'Delhi': 16, 'Mumbai': 17, 'Chennai': 5, 'Kochi': 19, 'Ahmedabad': 1, 'Chandigarh': 20},
    'Hyderabad': {'Chennai': 9, 'Kochi': 2, 'Delhi': 10, 'Mumbai': 3, 'Bangalore': 6, 'Kolkata': 12, 'Ahmedabad': 18, 'Chandigarh': 14},
    'Chennai': {'Kolkata': 10, 'Delhi': 11, 'Mumbai': 7, 'Bangalore': 13, 'Hyderabad': 8, 'Kochi': 4, 'Ahmedabad': 15, 'Chandigarh': 17},
    'Kolkata': {'Kochi': 2, 'Delhi': 5, 'Mumbai': 9, 'Bangalore': 3, 'Hyderabad': 16, 'Chennai': 6, 'Ahmedabad': 12, 'Chandigarh': 19},
    'Kochi': {'Ahmedabad': 1, 'Delhi': 14, 'Mumbai': 18, 'Bangalore': 10, 'Hyderabad': 4, 'Chennai': 7, 'Kolkata': 13, 'Chandigarh': 20},
    'Ahmedabad': {'Delhi': 8, 'Chandigarh': 7, 'Mumbai': 11, 'Bangalore': 2, 'Hyderabad': 17, 'Chennai': 12, 'Kolkata': 5, 'Kochi': 16},
    'Chandigarh': {'Bangalore': 2, 'Kolkata': 6, 'Delhi': 15, 'Mumbai': 10, 'Hyderabad': 13, 'Chennai': 18, 'Kochi': 3, 'Ahmedabad': 19}
}

root = tk.Tk()
root.title(" \u2708\uFE0F Flight Route Planner")
root.configure(bg='#E3F2FD')
root.geometry("880x650")

tk.Label(
    root, text="Flight Route Planner",
    font=('Segoe UI', 18, 'bold'),
    bg='#42A5F5', fg='white', pady=10
).pack(fill=tk.X, pady=(0, 15))

start_city = tk.StringVar(value="None")
end_city = tk.StringVar(value="None")

frame = tk.Frame(root, bg='#E3F2FD')
frame.pack(pady=10)

start_frame = tk.Frame(frame, bg='#E3F2FD')
start_frame.pack(side=tk.LEFT, padx=30)
end_frame = tk.Frame(frame, bg='#E3F2FD')
end_frame.pack(side=tk.LEFT, padx=30)

tk.Label(start_frame, text="Departure City", font=('Segoe UI', 11, 'bold'), bg='#E3F2FD').pack()
tk.Label(end_frame, text="Arrival City", font=('Segoe UI', 11, 'bold'), bg='#E3F2FD').pack()

for city in graph.keys():
    tk.Radiobutton(start_frame, text=city, variable=start_city, value=city, bg='#E3F2FD', anchor=tk.W).pack(fill=tk.X)
    tk.Radiobutton(end_frame, text=city, variable=end_city, value=city, bg='#E3F2FD', anchor=tk.W).pack(fill=tk.X)

result_label = tk.Label(
    root, text="Select your departure and arrival cities.",
    font=('Segoe UI', 11), wraplength=800, bg='#E3F2FD', fg='#1B4F72'
)
result_label.pack(pady=20)

tk.Button(
    root, text="Find Cheapest Route", command=calculate_shortest_path,
    bg='#1E88E5', fg='white', font=('Segoe UI', 12, 'bold'),
    padx=15, pady=5, relief="ridge"
).pack(pady=10)

root.mainloop()
