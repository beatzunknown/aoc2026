import math
from operator import mul
from collections import defaultdict

DIR = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
ANCHORS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

with open('06.txt', 'r') as f:
	data = [l.rstrip().split('-') for l in f.readlines()]
	conns = [(int(a), int(b)) for (a, b_split) in data for b in b_split.split(',')]

graph = defaultdict(set)
for a, b in conns:
	graph[a].add(b)
	graph[b].add(a)

corners = set(v for v in graph if len(graph[v]) == 2)
edges = set(v for v in graph if len(graph[v]) == 3)
others = set(graph.keys()) - corners - edges

n = math.isqrt(len(graph))
grid = [[0 for _ in range(n)] for _ in range(n)]
tl_corner = next(iter(corners))
grid[0][0] = tl_corner
coords = {tl_corner: (0, 0)}

# build top row
seen = set([tl_corner])
curr = next(iter(graph[tl_corner]))
for c in range(1, n):
	grid[0][c] = curr
	coords[curr] = (c, 0)
	seen.add(curr)
	curr = next(v for v in graph[curr] if v not in seen and v not in others)

# build rest of rows
for r in range(1, n):
	for c in range(n):
		v = next(v for v in graph[grid[r-1][c]] if v not in seen)
		grid[r][c] = v
		coords[v] = (c, r)
		seen.add(v)

# loop through each transform, derive x,y diff from 1 anchor,
# apply to each anchor and confirm lineup, then return 2026 node pos
for d in DIR:
	x, y = tuple(map(mul, coords[1], d))
	dx, dy = ANCHORS[1][0]-x, ANCHORS[1][1]-y
	anchors_matched = 0
	for node, pos in ANCHORS.items():
		x, y = tuple(map(mul, coords[node], d))
		anchors_matched += (x+dx, y+dy) == pos
	if anchors_matched == 3:
		x, y = tuple(map(mul, coords[2026], d))
		part_2 = f"{x+dx},{y+dy}"

print("Part 1:", grid[n//2][n//2])
print("Part 2:", part_2)
