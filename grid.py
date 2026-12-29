# grid.py
# Helper functions for working with a 2D grid of cells.
# 0 = empty, 1 = filled

def make_grid(rows, cols, fill=0):
    """Return a rows x cols grid filled with the value `fill`."""
    return [[fill for _ in range(cols)] for _ in range(rows)]


def set_cell(grid, row, col, value):
    """Set one cell to a value (0 or 1)."""
    grid[row][col] = value


def count_alive(grid):
    """Return how many cells are filled (equal to 1)."""
    return sum(sum(row) for row in grid)


def print_grid(grid):
    """Print the grid: '#' for filled, '.' for empty."""
    for row in grid:
        print(" ".join("#" if cell == 1 else "." for cell in row))


# This block runs only when you run this file directly.
if __name__ == "__main__":
    g = make_grid(5, 8)
    set_cell(g, 2, 3, 1)
    set_cell(g, 2, 4, 1)
    print_grid(g)
    print("Filled cells:", count_alive(g))