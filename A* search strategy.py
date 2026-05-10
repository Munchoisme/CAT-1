import heapq

# A* Search Algorithm Implementation
def a_star(graph, start, goal, heuristic):
    open_list = []
    heapq.heappush(open_list, (heuristic[start], 0, start, [start]))
    visited_costs = {start: 0}

    while open_list:#
        f, g, node, path = heapq.heappop(open_list)

        if node == goal:
            return path, g

        for neighbor, cost in graph.get(node, []):
            new_g = g + cost
            new_f = new_g + heuristic[neighbor]

            if neighbor not in visited_costs or new_g < visited_costs[neighbor]:
                visited_costs[neighbor] = new_g
                heapq.heappush(open_list, (new_f, new_g, neighbor, path + [neighbor]))

    return None, float("inf")

# Example graph and heuristic values
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3)],
    'D': [('G', 6)],
    'E': [('G', 2)],
    'F': [('G', 2)],
    'G': []
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 2,
    'D': 4,
    'E': 2,
    'F': 1,
    'G': 0
}


path, cost = a_star(graph, 'A', 'G', heuristic)
print("Best path:", path)
print("Total cost:", cost)