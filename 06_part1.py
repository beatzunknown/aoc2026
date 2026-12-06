from collections import defaultdict

with open('06.txt', 'r') as f:
	data = [l.rstrip().split('-') for l in f.readlines()]
	conns = [(int(a), int(b)) for (a, b_split) in data for b in b_split.split(',')]

graph = defaultdict(set)
for a, b in conns:
	graph[a].add(b)
	graph[b].add(a)

# keep moving inwards from corners and discovering neighbours
# until you reach centre (last to be seen)

corners = set(v for v in graph if len(graph[v]) == 2)
edges = set(v for v in graph if len(graph[v]) == 3)
others = set(graph.keys()) - corners - edges
all_seen = last_seen = curr_seen = corners.copy()

while curr_seen:
	last_seen = curr_seen
	curr_seen = set(v2 for v1 in curr_seen for v2 in graph[v1])
	curr_seen -= all_seen
	all_seen |= curr_seen

part_1 = next(iter(last_seen))

print("Part 1:", part_1)
