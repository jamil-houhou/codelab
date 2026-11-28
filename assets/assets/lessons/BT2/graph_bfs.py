from collections import deque

roads = {
    "Beirut": ["Jounieh", "Saida"],
    "Jounieh": ["Beirut", "Byblos"],
    "Byblos": ["Jounieh", "Tripoli"],
    "Saida": ["Beirut", "Tyre"],
    "Tripoli": ["Byblos"],
    "Tyre": ["Saida"],
}

def shortest_path(start, goal):        # Breadth-First Search
    queue = deque([[start]])
    seen = {start}
    while queue:
        path = queue.popleft()
        city = path[-1]
        if city == goal:
            return path
        for nxt in roads[city]:
            if nxt not in seen:
                seen.add(nxt)
                queue.append(path + [nxt])
    return None

print(" -> ".join(shortest_path("Tyre", "Tripoli")))
