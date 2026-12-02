from collections import deque

rotate = lambda q, n: q.rotate(n) or q

with open('02.txt', 'r') as f:
	data = f.readline().rstrip()

patt = "roygbv"
n = len(patt)

def solve(program, part):
	pos = dist = 0
	while program:
		new_pos = patt.index(program[0])
		if part == 2:
			new_pos = list(filter(lambda i: patt[i] in program, rotate(deque(range(n)[::-1]), pos+1)))[0]
		program.remove(patt[new_pos])
		dist += ((new_pos - pos + n) % n) or n
		pos = new_pos
	return dist

print("Part 1:", solve([c for c in data], 1))
print("Part 2:", solve([c for c in data], 2))
