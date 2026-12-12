from operator import add, sub, lt, gt, eq

OPS = {'+': add, '-': sub, '<': lt, '>': gt}

with open('11.txt', 'r') as f:
	instructions = [l.rstrip() for l in f.readlines()]

def execute_instruction(acc, i):
	i = i.split()
	if i[2] == 'acc':
		return OPS[i[3]](acc, int(i[4])) if len(i) <= 5 or OPS[i[7]](acc, int(i[8])) else acc
	else:
		return OPS[i[3]](int(i[2]), acc) if len(i) <= 5 or OPS[i[7]](acc, int(i[8])) else acc

def invert_instruction(i):
	# turns acc = prev + val into prev = acc - val
	# keeps acc = acc - val the same, since we use same instruction just in reverse order
	return i.replace('+', '-') if i.split()[2] == 'acc' else i

def merge_intervals(intervals: list) -> list:
    merged = []
    for a, b in sorted(intervals):
        if merged and a <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    return merged

part_1 = 2026
for i in instructions:
	part_1 = execute_instruction(part_1, i)

intervals = [(2026, 2026)]
for i in instructions[::-1]:
	i = i.split()
	inverted_i = invert_instruction(' '.join(i[:5]))
	op, limit = (i[7], int(i[8])) if len(i) > 5 else (None, None)
	new_intervals = []
	for l, r in intervals:
		prev_l, prev_r = execute_instruction(l, inverted_i), execute_instruction(r, inverted_i)
		prev_l, prev_r = min(prev_l, prev_r), max(prev_l, prev_r)

		# case when operation applied
		if not op and not limit:
			# no condition
			prev_l_cond, prev_r_cond = (prev_l, prev_r)
		else:
			# condition met
			if op == '<':
				prev_l_cond, prev_r_cond = prev_l, min(prev_r, limit - 1)
			else:
				prev_l_cond, prev_r_cond = max(prev_l, limit + 1), prev_r
		if prev_l_cond <= prev_r_cond:
			new_intervals.append((prev_l_cond, prev_r_cond))

		# case when operation not applied and condition not met
		if op and limit:
			if op == '<':
				prev_l_cond, prev_r_cond = max(l, limit), r
			else:
				prev_l_cond, prev_r_cond = l, min(r, limit)
			if prev_l_cond <= prev_r_cond:
				new_intervals.append((prev_l_cond, prev_r_cond))
	intervals = merge_intervals(new_intervals)

part_2 = sum(r - l + 1 for (l, r) in intervals)

print("Part 1:", part_1)
print("Part 2:", part_2)
