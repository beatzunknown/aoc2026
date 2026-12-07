from z3 import Real, Solver

with open('07.txt', 'r') as f:
	instructions = [l.rstrip().split() for l in f.readlines()]

solver = Solver()
for i in instructions:
	t = i[0]
	if i[2] == 'at':
		x, y = tuple(map(int, i[3].split(',')))
		solver.add(Real(f'x_{t}') == x)
		solver.add(Real(f'y_{t}') == y)
	elif i[3] == 'from':
		(dx, dy) = tuple(map(int, i[2].split(',')))
		solver.add(Real(f'x_{t}') == Real(f'x_{i[-1]}') + dx)
		solver.add(Real(f'y_{t}') == Real(f'y_{i[-1]}') + dy)
	elif i[2] == 'between':
		b, c = i[-3], i[-1]
		print(t, b, c)
		solver.add(2 * Real(f'x_{t}') == Real(f'x_{b}') + Real(f'x_{c}'))
		solver.add(2 * Real(f'y_{t}') == Real(f'y_{b}') + Real(f'y_{c}'))

solver.check()
model = solver.model()
print("Part 1:", f'{model[Real("x_SHOVEL")].as_string()},{model[Real("y_SHOVEL")].as_string()}')
print("Part 2:", f'{model[Real("x_X")].as_string()},{model[Real("y_X")].as_string()}')

