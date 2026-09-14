import networkx as nx;

# empty undirected graph
G = nx.Graph();

# adding nodes - represents intersections in osmnx
G.add_node("A");
G.add_node("B");
G.add_node("C");
G.add_node("D");

# adding edges - represents the streets in between nodes (in meters)
G.add_edge("A", "B", length=300); #(node1, node2, attribute)
G.add_edge("B", "C", length=400);
G.add_edge("C", "D", length=200);
G.add_edge("D", "A", length=500);

print(f"Nodes in graph: {list(G.nodes())}")
print(f"Edges in graph: {list(G.edges())}")

# attributes for a specific edge
edge_data = G.get_edge_data("A", "B") #(node1, node2)
print(f"Distance from A to B: {edge_data}")

# listing all neighbors from a node
neighbors_A = list(G.neighbors("A"))
print(f"Neighbors of A: {neighbors_A}")

# shortest path algorithm (builtin to nx)
path = nx.shortest_path(G, source="A", target="C", weight="length") # list of nodes in order representing path
print(f"Shortest path A -> C: {path}")

# getting total length
path_length = nx.shortest_path_length(G, source="A", target="C", weight="length") # gets total weight for shortest path
print(f"Length of shortest path A -> C: {path_length}m")

'''practice'''

# shortest path from B -> D
path_BD = nx.shortest_path(G, source="B", target="D", weight="length")
path_length_BD = nx.shortest_path_length(G, source="B", target="D", weight="length")
print(f"Shortest path B -> D is {path_BD} at {path_length_BD}m long")

# adding shortcut from B -> D 100m long
G.add_edge("B", "D", length=100)
path_BD = nx.shortest_path(G, source="B", target="D", weight="length")
path_length_BD = nx.shortest_path_length(G, source="B", target="D", weight="length")
print(f"New shortest path B -> D is {path_BD} at {path_length_BD}m long")

# perimeter from A -> B -> C -> D -> A
path = ["A", "B", "C", "D", "A"]
total_distance = nx.path_weight(G, path, weight="length") # adds up total weight in the path
print(f"Total path length: {total_distance}m")

print(list(G.edges("A", key=True)))
