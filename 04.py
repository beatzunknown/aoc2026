with open('04.txt', 'r') as f:
	data = [l.rstrip() for l in f.readlines()]

def solve(barcodes):
	instructions = 0
	for barcode in barcodes:
		n = len(barcode)
		for i in range(1, n+1):
			padded = barcode + ((i-n%i) * '?')
			valid = True
			# idea is to split padded barcode as a grid, where row size
			# is instruction length. Then ensure each column only has
			# one character, excluding the wildcards
			for j in range(i):
				valid = valid and len(set(padded[k] for k in range(j, len(padded), i)) - set('?')) <= 1
			if valid:
				instructions += i
				break
	return instructions

print("Part 1:", solve(data))
print("Part 2:", solve([''.join(data)]))
