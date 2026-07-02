import heapq
from .uninformed_search import get_neighbors

def a_star(grid, start, end):
    def heuristic(a, b):
        ## F = G + H
        ## G = cost from start to current node
        ## H = estimated cost from current node to end (chebyshev distance)
        ## and b are (x, y) coordinates
        return max(abs(a[0] - b[0]), abs(a[1] - b[1])) * 1 # (use minimum cost for heuristic)

    def move_cost(a, b):
        base = grid[b[1]][b[0]]

        return base
    
    
    open_set = []
    heapq.heappush(open_set, (0 + heuristic(start, end), 0, start))
    came_from = {}
    g_score = {start: 0}
    f_score = {start: heuristic(start, end)}

    while open_set:
        current_f, current_g, current = heapq.heappop(open_set)

        if current_g > g_score.get(current, float('inf')):
            continue

        if current == end:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return path[::-1]
        
        for neighbor in get_neighbors(grid, current):
            tentative_g_score = g_score[current] + move_cost(current, neighbor)

            if tentative_g_score < g_score.get(neighbor, float('inf')):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g_score
                f_score[neighbor] = tentative_g_score + heuristic(neighbor, end)
                heapq.heappush(open_set, (f_score[neighbor], g_score[neighbor], neighbor))