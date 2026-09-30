import osmnx as ox
import networkx as nx
import shapely
import time
import random

ox.settings.use_cache = True

TARGET_DIST = 5000 # meters
START = (38.846, -77.411) # 13573 Dianthus Ct

def initial_graph(start, distance):
    return ox.graph_from_point(start,
                               dist=(distance/2)*0.75,
                               network_type="walk")

def find_midpoints(G, G_undirected, start, margin):
    '''returns a list of all nodes that are halfway away from start, within margins'''
    half_dist = TARGET_DIST/2

    # distances to all nodes
    node_distances = nx.single_source_dijkstra_path_length(G, 
                                                           start,
                                                           weight="length")
    midpoints = [node for node, dist in node_distances.items()
                if abs(dist-half_dist) <= margin
                and G_undirected.degree(node) >= 3] # prevents dead ends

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

def find_loop(G_projected, G_return, start_node, midpoint):
    
    out = nx.shortest_path(G_return, 
                           start_node,
                           midpoint,
                           weight="length")

    buffer = create_buffer(G_projected, out, 100)
    in_buffer = nodes_in_buffer(G_projected, buffer)
    print(f"buffer of {buffer.area}m^2")
    print(f"{len(in_buffer)} nodes inside the buffer")
    
    # G_return = G_undirected.copy()
    # penalize_path(G_return, out)
    penalize_buffer(G_return, in_buffer)
    back = nx.shortest_path(G_return,
                            midpoint,
                            start_node,
                            weight="length")

    return out + back[1:]

def main():
    G = initial_graph(START, TARGET_DIST)
    G_undirected = ox.convert.to_undirected(G)
    G_projected = ox.project_graph(G_undirected) # to create buffer (in meters)

    start_node = ox.distance.nearest_nodes(G, X=START[1], Y=START[0])

    midpoints = find_midpoints(G, G_undirected, start_node, 100)
    print(f"{len(midpoints)} possible turn-around points")

    if not midpoints:
        raise ValueError("there are no possible midpoints")
    else:
        best_loop = find_loop(G_projected, G_undirected.copy(), start_node, midpoints[0])
        dist = nx.path_weight(G, best_loop, weight="length")
        lowest_error = round(abs(dist-TARGET_DIST)/TARGET_DIST, 4)

        # finding best midpoint from a sample of 15 (or all midpoints if less than 15 midpoints)
        for midpoint in random.sample(midpoints[1:], k= 14 if len(midpoints) >= 15 else len(midpoints)-1):
            # error handle for no path
            loop = find_loop(G_projected, G_undirected.copy(), start_node, midpoint)
            loop_len = nx.path_weight(G, loop, weight="length")
            error = round(abs(loop_len-TARGET_DIST)/TARGET_DIST, 4)

            if error < lowest_error: # better loop found
                best_loop = loop
                lowest_error = error

        best_len = nx.path_weight(G, best_loop, weight="length") 
        print(f"Ran a total of {best_len}m!, Off of target by {lowest_error*100}%")

        ox.plot_graph_route(G, best_loop, route_color="red")

main()
