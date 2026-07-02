import pygame
from algorithms.uninformed_search import dfs, bfs, uniform_cost_search
from algorithms.informed_search import a_star
import time

pygame.init()

WIDTH, HEIGHT = 400, 300
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Grid Editor")

clock = pygame.time.Clock()

running = True
ANIMATION_DELAY = 120

last_update = {"DFS": 0, "BFS": 0, "UCS": 0, "A*": 0}

# Grid settings
CELL_SIZE = 25
COLS = WIDTH // CELL_SIZE
ROWS = HEIGHT // CELL_SIZE

# Terrain types
EMPTY = 0
WALL = 20
MUD = 5
WATER = 3
START = "START"
END = "END"

# Colors
COLORS = {
    EMPTY: (255, 255, 255),
    WALL: (30, 30, 30),
    MUD: (139, 69, 19),
    WATER: (50, 120, 255),
    "START": (0, 255, 0),
    "END": (255, 0, 0)
}

# Grid
grid = [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]

# Start / End positions
start_pos = None
end_pos = None

tool_type = "WALL"  # Default tool

# Todo:
# 1. Create a grid to represent the grid map
# 2. Render the grid on screen
# 3. Interact with grid to add obstacles and set start and end points

grid = [[0 for _ in range(16)] for _ in range(12)]

path_dfs = None
path_bfs = None
path_ucs = None
path_a_star = None
path_index = {"DFS": 0, "BFS": 0, "UCS": 0, "A*": 0}


def draw_grid(grid):
    for i in range(16):
        for j in range(12):
            color = COLORS.get(grid[j][i], (200, 200, 200))
            rect = (i * 25, j * 25, 25, 25)
            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, (0, 0, 0), rect, 1)

    start_color = COLORS.get(START, (0, 255, 0))
    end_color = COLORS.get(END, (255, 0, 0))
    if start_pos:
        rect = (start_pos[0] * 25, start_pos[1] * 25, 25, 25)
        pygame.draw.rect(screen, start_color, rect)
    if end_pos:
        rect = (end_pos[0] * 25, end_pos[1] * 25, 25, 25)
        pygame.draw.rect(screen, end_color, rect)


def get_mouse_grid_pos():
    mouse_x, mouse_y = pygame.mouse.get_pos()
    grid_x = mouse_x // 25
    grid_y = mouse_y // 25
    return grid_x, grid_y


def draw_path(path, index, color=(255, 255, 0)):
    for node in path[:index]:
        rect = (node[0] * 25, node[1] * 25, 25, 25)
        pygame.draw.rect(screen, color, rect)


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                tool_type = WALL
            elif event.key == pygame.K_2:
                tool_type = MUD
            elif event.key == pygame.K_3:
                tool_type = WATER
            elif event.key == pygame.K_s:
                tool_type = START
            elif event.key == pygame.K_e:
                tool_type = END
            elif event.key == pygame.K_0:
                tool_type = EMPTY
            elif event.key == pygame.K_SPACE:
                if start_pos and end_pos and path_dfs is None:
                    path_dfs = dfs(grid, start_pos, end_pos)
                    path_bfs = bfs(grid, start_pos, end_pos)
                    path_ucs = uniform_cost_search(grid, start_pos, end_pos)
                    path_a_star = a_star(grid, start_pos, end_pos)
            elif event.key == pygame.K_r:
                grid = [[0 for _ in range(16)] for _ in range(12)]
                start_pos = None
                end_pos = None
                path_dfs = None
                path_bfs = None
                path_ucs = None
                path_a_star = None
    screen.fill((255, 255, 255))

    draw_grid(grid)

    i, j = get_mouse_grid_pos()
    if 0 <= i < 16 and 0 <= j < 12:
        if pygame.mouse.get_pressed()[0]:
            if tool_type == START:
                if start_pos:
                    grid[start_pos[1]][start_pos[0]] = EMPTY
                start_pos = (i, j)
            elif tool_type == END:
                if end_pos:
                    grid[end_pos[1]][end_pos[0]] = EMPTY
                end_pos = (i, j)
            else:
                grid[j][i] = tool_type
        if pygame.mouse.get_pressed()[2]:
            grid[j][i] = EMPTY

    if path_dfs:
        current_time = pygame.time.get_ticks()
        draw_path(path_dfs, path_index["DFS"], color=(255, 255, 0))
        if path_index["DFS"] < len(path_dfs):
            if current_time - last_update["DFS"] > ANIMATION_DELAY:
                path_index["DFS"] += 1
                last_update["DFS"] = current_time

    if path_bfs:
        current_time = pygame.time.get_ticks()
        draw_path(path_bfs, path_index["BFS"], color=(0, 255, 255))
        if path_index["BFS"] < len(path_bfs):
            if current_time - last_update["BFS"] > ANIMATION_DELAY:
                path_index["BFS"] += 1
                last_update["BFS"] = current_time

    if path_ucs:
        current_time = pygame.time.get_ticks()
        draw_path(path_ucs, path_index["UCS"], color=(128, 0, 128))
        if path_index["UCS"] < len(path_ucs):
            if current_time - last_update["UCS"] > ANIMATION_DELAY:
                path_index["UCS"] += 1
                last_update["UCS"] = current_time

    if path_a_star:
        current_time = pygame.time.get_ticks()
        draw_path(path_a_star, path_index["A*"], color=(255, 165, 0))
        if path_index["A*"] < len(path_a_star):
            if current_time - last_update["A*"] > ANIMATION_DELAY:
                path_index["A*"] += 1
                last_update["A*"] = current_time

    print(f"DFS: {len(path_dfs) if path_dfs else 'No path'} | BFS: {len(path_bfs) if path_bfs else 'No path'} | UCS: {len(path_ucs) if path_ucs else 'No path'} | A*: {len(path_a_star) if path_a_star else 'No path'}")

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
