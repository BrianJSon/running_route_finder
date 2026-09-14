import osmnx as ox
import networkx as nx

# downloads a network within 300m of the given location (via address)
# network_type="walk" -> pedestrian paths, sidewalks, streets
G_map = ox.graph_from_address("Times Square, New York, NY", dist=300, network_type="walk")

# get nodes/edges via .nodes()/.edges() methods on the Graph 
print(f"Graph type downloaded: {type(G_map)}")
print(f"Number of nodes (intersections): {len(G_map.nodes())}")
print(f"Number of edges (streets): {len(G_map.edges())}")

# nodes = numeric IDs (42458371) - stores (x, y)/(lon, lat) coords
# edges = stores two nodes - stores attributes (length, name, highway, etc.)

# getting first node in the graph
sample_node = list(G_map.nodes())[0]
node_attributes = G_map.nodes[sample_node]
print(f"Node ID: {sample_node}")
print(f"Node Attributes: {node_attributes}")

# getting first edge in graph
sample_edge = list(G_map.edges(data=True))[0]
u, v, data = sample_edge
print(f"Edge from {u} to {v}")
print(f"Street Name: {data.get('name', 'Unnamed street')}")
print(f"Segment length: {data.get('length')}m")

start_node = list(G_map.nodes())[0]
end_node = list(G_map.nodes())[20]

# nx.shortest_path(Graph, start, target, weight) - returns shortest path
path = nx.shortest_path(G_map, start_node, end_node, weight="length")
# nx.path_weight(Graph, path, weight) - returns length of shortest path by weight
total_meters = nx.path_weight(G_map, path, weight="length")


print(f"Edges: {list(G_map.edges(start_node, keys=True))}")
print(f"Route from {start_node} to {end_node}")
print(f"Path sequence: {path}")
print(f"Total distance: {total_meters}m")

# plotting route on top of street graph
fig, ax = ox.plot_graph_route(G_map, path, route_color="r", route_linewidth=4)