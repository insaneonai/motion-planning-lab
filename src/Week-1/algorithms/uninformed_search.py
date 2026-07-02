EMPTY = 0
WALL = 20
MUD = 5
WATER = 3

RESTRICTED = (WALL, MUD)


def dfs(grid, start, end, visited=None):
    if visited is None:
        visited = set()

    if start == end:
        return [start]

    visited.add(start)

    neighbors = get_neighbors(grid, start)
    for node in neighbors:
        if node not in visited and (grid[node[1]][node[0]] not in RESTRICTED):
            path = dfs(grid, node, end, visited)
            if path:
                return [start] + path

    return None


def bfs(grid, start, end):
    visited = set()

    queue = []
    parent = {}

    queue.append(start)
    visited.add(start)

    while queue:
        node = queue.pop(0)

        if node == end:
            path = []

            while node != start:
                path.append(node)
                node = parent[node]

            path.append(start)
            return path[::-1]

        neighbors = get_neighbors(grid, node)
        for neighbor in neighbors:
            if neighbor not in visited and (grid[neighbor[1]][neighbor[0]] not in RESTRICTED):
                visited.add(neighbor)
                queue.append(neighbor)
                parent[neighbor] = node

    return None


def uniform_cost_search(grid, start, end):
    visited = set()
    queue = []
    parent = {}
    cost = {start: 0}
    queue.append((start, 0))

    while queue:
        node, current_cost = queue.pop(0)

        if node == end:
            path = []
            while node != start:
                path.append(node)
                node = parent[node]
            path.append(start)
            return path[::-1]

        visited.add(node)
        neighbors = get_neighbors(grid, node)
        for n in neighbors:
            if n not in visited:
                new_cost = current_cost + grid[n[1]][n[0]]
                if n not in cost or new_cost < cost[n]:
                    cost[n] = new_cost
                    queue.append((n, new_cost))
                    parent[n] = node

    return None


def get_neighbors(grid, node):
    ds = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]

    neighbors = []
    for dx, dy in ds:
        new_x, new_y = node[0] + dx, node[1] + dy
        if 0 <= new_x < len(grid[0]) and 0 <= new_y < len(grid) and (grid[new_y][new_x] != WALL):
            neighbors.append((new_x, new_y))
    return neighbors
