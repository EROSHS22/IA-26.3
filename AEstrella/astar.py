"""A* sobre una cuadrícula con menú en terminal.

Se mueve en 4 direcciones con costo 1 y usa distancia Manhattan como heurística,
que es admisible para ese tipo de movimiento: nunca sobreestima, así que el camino es óptimo.
"""
import heapq
import random

WALL, FREE, PATH, START, GOAL = "#", ".", "*", "S", "G"
MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def main():
    grid = Grid(rows=10, columns=15)
    options = {
        "1": ("Mostrar cuadrícula", lambda: grid.show()),
        "2": ("Cambiar inicio", lambda: set_point(grid, "start")),
        "3": ("Cambiar meta", lambda: set_point(grid, "goal")),
        "4": ("Poner/quitar muro", lambda: toggle_wall(grid)),
        "5": ("Muros aleatorios", lambda: grid.randomize_walls(density=0.25)),
        "6": ("Limpiar muros", lambda: grid.walls.clear()),
        "7": ("Buscar camino con A*", lambda: run_search(grid)),
    }
    while True:
        print("\n=== A* ===")
        for key, (label, _) in options.items():
            print(f"{key}. {label}")
        print("0. Salir")
        choice = input("> ").strip()
        if choice == "0":
            return
        if choice in options:
            options[choice][1]()
        else:
            print("Opción inválida")


class Grid:
    def __init__(self, rows, columns):
        self.rows = rows
        self.columns = columns
        self.start = (0, 0)
        self.goal = (rows - 1, columns - 1)
        self.walls = set()

    def contains(self, cell):
        row, column = cell
        return 0 <= row < self.rows and 0 <= column < self.columns

    def neighbors(self, cell):
        row, column = cell
        for row_step, column_step in MOVES:
            neighbor = (row + row_step, column + column_step)
            if self.contains(neighbor) and neighbor not in self.walls:
                yield neighbor

    def randomize_walls(self, density):
        self.walls = {
            (row, column)
            for row in range(self.rows)
            for column in range(self.columns)
            if random.random() < density
        } - {self.start, self.goal}

    def show(self, path=()):
        print("   " + "".join(str(column % 10) for column in range(self.columns)))
        for row in range(self.rows):
            line = "".join(self.symbol((row, column), path) for column in range(self.columns))
            print(f"{row:2} {line}")

    def symbol(self, cell, path):
        if cell == self.start:
            return START
        if cell == self.goal:
            return GOAL
        if cell in self.walls:
            return WALL
        return PATH if cell in path else FREE


def a_star(grid):
    """Devuelve (camino, nodos expandidos). El camino está vacío si la meta es inalcanzable."""
    frontier = [(manhattan(grid.start, grid.goal), 0, grid.start)]
    came_from = {grid.start: None}
    cost_so_far = {grid.start: 0}
    expanded = 0

    while frontier:
        _, cost, current = heapq.heappop(frontier)
        if cost > cost_so_far[current]:
            continue  # entrada vieja de la cola: ya encontramos un camino más barato a este nodo
        expanded += 1
        if current == grid.goal:
            return rebuild_path(came_from, current), expanded

        for neighbor in grid.neighbors(current):
            new_cost = cost + 1
            if new_cost < cost_so_far.get(neighbor, float("inf")):
                cost_so_far[neighbor] = new_cost
                came_from[neighbor] = current
                priority = new_cost + manhattan(neighbor, grid.goal)
                heapq.heappush(frontier, (priority, new_cost, neighbor))

    return [], expanded


def manhattan(cell, other):
    return abs(cell[0] - other[0]) + abs(cell[1] - other[1])


def rebuild_path(came_from, cell):
    path = []
    while cell is not None:
        path.append(cell)
        cell = came_from[cell]
    return path[::-1]


def run_search(grid):
    path, expanded = a_star(grid)
    grid.show(path)
    if path:
        print(f"Camino de {len(path) - 1} pasos, {expanded} nodos expandidos")
    else:
        print(f"No hay camino ({expanded} nodos expandidos)")


def set_point(grid, attribute):
    cell = ask_cell(grid)
    if cell is None:
        return
    grid.walls.discard(cell)
    setattr(grid, attribute, cell)


def toggle_wall(grid):
    cell = ask_cell(grid)
    if cell is None or cell in (grid.start, grid.goal):
        print("No se puede poner muro ahí")
        return
    grid.walls ^= {cell}


def ask_cell(grid):
    try:
        row, column = map(int, input("fila columna: ").split())
    except ValueError:
        print("Escribe dos números, por ejemplo: 3 4")
        return None
    if not grid.contains((row, column)):
        print("Fuera de la cuadrícula")
        return None
    return row, column


if __name__ == "__main__":
    main()
