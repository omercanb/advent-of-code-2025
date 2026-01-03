import math
from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int
    z: int

def distance(point1: Point, point2: Point):
    dx = (point1.x - point2.x)
    dy = (point1.y - point2.y)
    dz = (point1.z - point2.z)
    return math.sqrt(dx**2 + dy**2 + dz**2)

def part1():
    lines = open('input.txt').read().splitlines()
    points = []
    for line in lines:
        x, y, z = line.split(',')
        points.append(Point(int(x), int(y), int(z)))
    # Find the distances between all pairs
    distances = {}
    for i in range(len(points)):
        distances[i] = []
        for j in range(i + 1, len(points)):
            distances[i].append((j, distance(points[i], points[j])))

    distance_list = []
    for point in distances:
        for other_point, distance_between in distances[point]:
            distance_list.append((distance_between, point, other_point))

    # Find the shortest 1000 distances
    distance_list.sort()
    shortest_connections = distance_list[:1000]

    # The connections form a graph
    connection_graph = {}
    for connection in shortest_connections:
        distance_between, point, other_point = connection
        if point not in connection_graph:
            connection_graph[point] = []
        if other_point not in connection_graph:
            connection_graph[other_point] = []
        connection_graph[point].append(other_point)
        connection_graph[other_point].append(point)

    # Find disconnected subgraphs in this graph
    subgraphs = []
    visited = set()
    for start in connection_graph:
        if start in visited:
            continue
        stack = [start]
        visited.add(start)
        subgraph = []
        while stack:
            cur = stack.pop()
            subgraph.append(points[cur])
            for n in connection_graph[cur]:
                if n not in visited:
                    visited.add(n)
                    stack.append(n)
        subgraphs.append(subgraph)


    print("Subgraphs")
    for sub in subgraphs:
        print(sub)

    sizes_of_subgraphs = list(map(len, subgraphs))
    sizes_of_subgraphs.sort(reverse=True)
    # Multiply the largest 3
    print(sizes_of_subgraphs[0] * sizes_of_subgraphs[1] * sizes_of_subgraphs[2])
    pass

def part2():
    # Keep adding new connections until all nodes are connected


part1()
