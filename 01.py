import math
from collections import defaultdict, Counter
from functools import lru_cache, reduce
from itertools import combinations, groupby
from z3 import Int, Optimize

with open('01.txt', 'r') as f:
	nums = [int(l.rstrip()) for l in f.readlines()]

counts = Counter(nums)

part_1 = math.prod(sorted(counts, key=counts.get)[-3:])
part_2 = math.prod(sorted(counts, key=counts.get)[:3])

print("Part 1:", part_1)
print("Part 2:", part_2)
