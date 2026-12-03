from itertools import product

with open('03.txt', 'r') as f:
	grid = [[c for c in l.rstrip()] for l in f.readlines()]

n = len(grid)
part_1 = 0
part_2 = 0

for x, y in product(range(n-1), range(n-1)):
	if grid[y][x] != '#':
		continue
	for dx, dy in product(range(1, n-x), range(0, n-y)):
		if y+dy+dx >= n or x-dy < 0:
			continue
		# check all other 3 corners
		if all(c == '#' for c in [grid[y+dx][x-dy], grid[y+dy+dx][x+dx-dy], grid[y+dy][x+dx]]):
			part_1 += (dy == 0)
			part_2 += 1

print("Part 1:", part_1)
print("Part 2:", part_2)
