import osmnx as ox
import networkx as nx

# START = (lat, long)
START = (38.8425792, -77.4173914)
TARGET_MILES = 4
TARGET_DIST = TARGET_MILES * 1609.34 # target distance for loop in meters
EPSILON = 0.3 * 1609.34 # 0.3 mi --> meters; ensures some room for error up to 0.3 mi

# creating a graph that extends a distance out from start point
G = ox.graph_from_point(
    START, 
    dist=TARGET_DIST, 
    network_type='walk'
    )

# getting closest node to the point the user wants to start at
start_node = ox.distance.nearest_nodes(G, X=START[1], Y=START[0]) # X = long, Y = lat

solutions = []

def dfs(node, dist, path):
    '''applies dfs search to search for a loop
       node - current node (intersection) we are expanding 
       dist (int) - total distance to get to current node 
       path (list(nodes)) - list of nodes previously taken to get to current node
    '''
    # current path is too long/too short
    if (dist > TARGET_DIST + EPSILON or 
        (node == start_node and dist < TARGET_DIST - EPSILON)): 
        return

    # found a solution
    if node == start_node and abs(dist-TARGET_DIST) < EPSILON:
        solutions.append(path.copy())
        return
    
    for neighbor in list(G.neighbors(node)):
        # expanding neighbors
        if neighbor in path: # prevents cycles
            continue

        edge_data = G.get_edge_data(node, neighbor)
        length = min(d['length'] for d in edge_data.values()) # getting shortest path to next node

        '''
        # optmizing - if straight line distance to goal > remaining distance, end path
        # great_circle - straight line distance on a sphere (earth)
        remaining = ox.distance.great_circle(G.nodes[neighbor]['y'], G.nodes[neighbor]['x'],
                                             G.nodes[start_node]['y'], G.nodes[start_node]['x'])
        if remaining > (TARGET_DIST - dist) + EPSILON * 2:
            continue
        '''

        dfs(neighbor, dist+length, path+[neighbor])

dfs(start_node, 0, [start_node])

route = solutions[0]
ox.plot.plot_graph_route(G, route)