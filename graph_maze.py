from collections import deque
import matplotlib.pyplot as plt
import numpy as np

MAZE = [
    "S.#.....",
    "..#.##..",
    ".#..#..#",
    ".###....",
    ".....#E.",
]


def find_pos(grid, target):
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val == target:
                return (r, c)
    return None


def get_neighbors(grid, r, c):
    rows, cols = len(grid), len(grid[0])
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
            yield (nr, nc)


def reconstruct_path(parent, start, goal):
    if goal not in parent:
        return []
    path = []
    curr = goal
    while curr != start:
        path.append(curr)
        curr = parent[curr]
    path.append(start)
    path.reverse()
    return path


def search_steps(grid, start, goal, mode="BFS"):
    frontier = deque([start]) if mode == "BFS" else [start]
    parent = {start: None}
    visited = set()
    frames = []

    while frontier:
        curr = frontier.popleft() if mode == "BFS" else frontier.pop()
        if curr in visited:
            continue
        visited.add(curr)
        frames.append((set(visited), curr, []))

        if curr == goal:
            path = reconstruct_path(parent, start, goal)
            frames.append((set(visited), curr, path))
            return frames

        neighbors = list(get_neighbors(grid, *curr))
        if mode == "DFS":
            neighbors = list(reversed(neighbors))

        for nxt in neighbors:
            if nxt not in parent:
                parent[nxt] = curr
                frontier.append(nxt)

    return frames


def animate_search(grid, mode="BFS"):
    start = find_pos(grid, "S")
    goal = find_pos(grid, "E")
    frames = search_steps(grid, start, goal, mode=mode)

    rows, cols = len(grid), len(grid[0])
    fig, ax = plt.subplots()
    ax.set_title(f"Maze Solver - {mode}")
    ax.set_xticks(np.arange(-0.5, cols, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, rows, 1), minor=True)
    ax.grid(which="minor", color="gray", linestyle="-", linewidth=0.5)
    ax.tick_params(which="both", bottom=False, left=False, labelbottom=False, labelleft=False)

    for visited, curr, path in frames:
        ax.clear()
        ax.set_title(f"Maze Solver - {mode}")
        ax.set_xticks(np.arange(-0.5, cols, 1), minor=True)
        ax.set_yticks(np.arange(-0.5, rows, 1), minor=True)
        ax.grid(which="minor", color="gray", linestyle="-", linewidth=0.5)
        ax.tick_params(which="both", bottom=False, left=False, labelbottom=False, labelleft=False)

       
        board = np.zeros((rows, cols, 3))
        board[:, :] = [1.0, 1.0, 1.0] 

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "#":
                    board[r, c] = [0.15, 0.15, 0.15]  

        for vr, vc in visited:
            board[vr, vc] = [0.68, 0.85, 0.98] 

        for pr, pc in path:
            board[pr, pc] = [0.20, 0.78, 0.35]

        cr, cc = curr
        board[cr, cc] = [0.95, 0.75, 0.10] 

        sr, sc = start
        er, ec = goal
        board[sr, sc] = [0.10, 0.45, 0.90]  
        board[er, ec] = [0.90, 0.25, 0.25]  

        ax.imshow(board)
        plt.pause(0.15)

    plt.show()


if __name__ == "__main__":
    animate_search(MAZE, mode="BFS")
    animate_search(MAZE, mode="DFS")