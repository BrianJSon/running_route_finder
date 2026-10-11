# Running Route Finder

## Overview
Takes a starting point (lat/long coordinates) and target distance (meters) and outputs a running loop as close to the target distance as possible.

### Motivation
When moving to a new area or simply wanting a fresh running loop, it can be difficult to come up with a route from scratch. Being a runner myself and having moved houses, it was difficult to adjust and continue my running routine. Thus, I created this program to come up with new running routes from my house that I can run.

## Methodology
* **Street Network Data** - Utilizes `OSMnx` to fetch street map data within a `(target_distance/2)`m radius of the starting point (reduces loading unnecessary data since loops won't go further out than halfway)
* **Street Graph Modeling** - Utilizes `NetworkX` to translate street data into a graph structure where intersections = nodes & roads = edges
* **Logic**
     - Finds a list of midpoints (nodes `(target_distance/2)`m away from the starting point) to serve as a turnaround point.
     - Penalizes the edge weights of the nodes nearby this outward path using `Shapely` by turning the path into a `LineString` object and creating a buffer around it. Then converts nodes to `Point` objects to check whether they fall within the buffer, and penalizes their edges if they do.
          - This prevents an "out-and-back" and leads to a more circular/elliptical loop shape.
    - Finds the path back to the starting point using `nx.shortest_path()`.
         - Out path + back path = loop.
* **Error reducing** - Picks out 15 midpoints (or all midpoints if <= 15 midpoints) to calculate the loop, and selects the one with the lowest error rate to show the user.

## Sample Run Cases
Starting location = `(lat=33.7865, long=-84.3738)` <-- Piedmont Park, Atlanta, GA

<img width="475" height="469" alt="image" src="https://github.com/user-attachments/assets/1726df6b-6d00-40e7-8f88-e248371f2bb0" />

```
Console:
884 possible turn-around points
...
638 nodes inside the buffer
Ran a total of 5219.735749658348m!, Off of target by 4.390000000000001%
```

## Future Goals
### Features
* Filter routes based on factors such as elevation, # of road crossings, scenery, etc.
* Allow users to save their favorite routes in an account
### Optimization
* Reduce the initial data loading stage of OSMnx
* Implement a way to find the loop with the lowest error rate beyond just the arbitrary 15 loops examined
### User Interface
* Create a frontend for a website to house the running route finder
* Create a more visually appealing map to display the shortest running route
* Add an interactive map for the user
     - Allows the user to click on the map to set as starting point
     - Allows the user to zoom & drag around the map to look at the map
