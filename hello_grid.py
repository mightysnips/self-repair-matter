# hello_grid.py
# My first program: print a grid of cells.

size = 5

for row in range(size):
    line = ""
    for col in range(size):
        line += "# "
    print(line)

print("Grid printed:", size, "x", size)