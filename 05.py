from functools import reduce
from itertools import product

def func(btn):
	if btn == 'bksp':
		return lambda val: val // 10
	elif btn == 'oct':
		return lambda val: int(format(val, 'o'))
	elif len(btn) == 1:
		return lambda val: int(btn) if not val else val*10 + int(btn)
	elif '->' in btn:
		return lambda val: int(str(val).replace(btn[0], btn[-1]))
	elif btn[0] == '*':
		return lambda val: val * int(btn[-1])
	elif btn[0] == '/':
		return lambda val: val // int(btn[-1])

with open('05.txt', 'r') as f:
	buttons = [b[1:-1] for b in f.readline().rstrip().split(' ')]
	funcs = [func(b) for b in buttons]
	visited = set([0])

queue = [(0, func) for func in funcs]
while queue:
	val, fn = queue.pop()
	new_val = fn(val)
	if new_val > 9999 or new_val == val or new_val in visited:
		continue
	visited.add(new_val)
	for func in funcs:
		queue.append((new_val, func))

part_1 = sum(set(reduce(lambda acc, x: x(acc), list(l), 0) for l in product(funcs, repeat=3)))
part_2 = sum(visited)

print("Part 1:", part_1)
print("Part 2:", part_2)
