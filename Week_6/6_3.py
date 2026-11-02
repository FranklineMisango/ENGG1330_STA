# Subclass:
# Group:
# Name:
# Student ID:

def copy_grid(grid: list) -> list:
    row_list = []
    for row in grid:
        row_list.append(row.copy())
    return row_list                  


    return row_list
rows = int(input())
columns = int(input())
grid = []
for r in range(rows):
    row = []
    for c in range(columns):
        row.append(int(input()))
    grid.append(row)
row_index = int(input())
column_index = int(input())
replacement = int(input())
trial = copy_grid(grid)
trial[row_index][column_index] = replacement
print(grid)
print(trial)
print(trial[row_index] is grid[row_index])
