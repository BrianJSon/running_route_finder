import osmnx as ox
import networkx as nx
import shapely
import time

ox.settings.use_cache = True

TARGET_DIST = 5000 # meters
START = (33.7745, -84.3916) # Piedmont Park, Atlanta, GA

def initial_graph(start, distance):
    return ox.graph_from_point(start,
                               dist=(distance/2)*0.75,
                               network_type="walk")

def penalize_path(G, path):
    # multiplying every edge in between nodes by 10 to ensure we don't return to it
    for node1, node2 in zip(path[:-1], path[1:]):
        if G.has_edge(node1, node2):
            for key in G_return[node1][node2]: # G_return[node1][node2] = edge in between nodes
                G_return[node1][node2][key]["length"] *= 10

def find_midpoints(G, start, margin):
    '''returns a list of all nodes that are halfway away from start, within margins'''
    half_dist = TARGET_DIST/2

    # distances to all nodes
    node_distances = nx.single_source_dijkstra_path_length(G, 
                                                           start,
                                                           weight="length")
    midpoints = [node for node, dist in node_distances.items()
                if abs(half_dist - margin) <= dist
                and G_undirected.degree(node) >= 2] # prevents dead ends

    return midpoints

def create_buffer(G, route, size):
    '''maps the route into a LineString object and creates a buffer of size'''
    # Consider: what if route has < 2 nodes
    if len(route) >= 2:
        linestring = shapely.LineString([(G.nodes[node]["x"], G.nodes[node]["y"]) 
                                        for node in route])
        buffer = linestring.buffer(size)
        return buffer
    else:
        raise ValueError("route must be at least two nodes")

def nodes_in_buffer(G, buffer):
    '''wraps every node in Point object and adds it to a list if contained within buffer'''
    in_buffer = []

    for node, data in G.nodes(data=True):
        point = shapely.Point(data["x"], data["y"])
        if buffer.contains(point):
            in_buffer.append(node)
    
    return in_buffer

def penalize_buffer(G, nodes_in_buffer):
    '''penalize every edge within the buffer'''
    # for neighbor in G.neighbors(node), add to set (min(node, neighbor), max(node, neighbor)) <- standardizes the node ID to prevent duplicates
    edges = set()
    for node in nodes_in_buffer: # creating a set of all unique edges within the buffer
        for neighbor in G.neighbors(node):
            edges.add((min(node, neighbor), max(node, neighbor)))

    # loop over the edges & penalize within the graph
    for node1, node2 in edges:
        for key in G[node1][node2]: # G[node1][node2] = edge in between nodes
                G[node1][node2][key]["length"] *= 10

G = initial_graph(START, TARGET_DIST)
G_undirected = ox.convert.to_undirected(G)
G_projected = ox.project_graph(G_undirected) # to create buffer (in meters)

start_node = ox.distance.nearest_nodes(G, X=START[1], Y=START[0])

midpoints = find_midpoints(G, start_node, 100)
print(f"{len(midpoints)} possible turn-around points")

if midpoints:
    target_midpoint = midpoints[0]

    out = nx.shortest_path(G_undirected, 
                           start_node,
                           target_midpoint,
                           weight="length")

    buffer = create_buffer(G_projected, out, 100)
    in_buffer = nodes_in_buffer(G_projected, buffer)
    print(f"buffer of {buffer.area}m^2")
    print(f"{len(in_buffer)} nodes inside the buffer")
    
    G_return = G_undirected.copy()
    # penalize_path(G_return, out)
    penalize_buffer(G_return, in_buffer)
    back = nx.shortest_path(G_return,
                            target_midpoint,
                            start_node,
                            weight="length")

    loop = out + back[1:]

    total_len = nx.path_weight(G, loop, weight="length")
    error = round(abs(total_len-TARGET_DIST)/TARGET_DIST, 4)
    print(f"Ran a total of {total_len}m!, Off of target by {error*100}%")

    ox.plot_graph_route(G, loop, route_color="red")