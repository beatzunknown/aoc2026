with open('08.txt', 'r') as f:
	seed = f.readline().rstrip().split()[-1]
	start = int(f.readline().rstrip().split()[-1])
	size = int(f.readline().rstrip().split()[-1])

def triangle(n):
	return n*(n+1)//2

def triangle_root(x):
	return (math.isqrt(8 * x + 1) -1 ) // 2

def get_pass_char(i):
	# positions are all 1-indexed here
	while i > len(seed):
		post_seed = i - len(seed)
		# the step that generated the triangle sequence
		# containing the password char at index i
		step = triangle_root(post_seed)
		if triangle(step) < post_seed:
			step += 1
		# index within the step containing char, is relative to end of prior step
		index_within_step = post_seed - triangle(step-1)
		# step x appends data from positions x -> 2x, and since it is reversed
		# we subtract the index within step
		i = 2 * step - index_within_step
	return seed[i-1]

print("Part 1:", ''.join(get_pass_char(i) for i in range(start, start+size)))
start += 100000000000000
print("Part 2:", ''.join(get_pass_char(i) for i in range(start, start+size)))
