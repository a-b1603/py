import random

while True:

	r = int(input("랜덤값 상한: "))
	bounds = []
	nbounds = int(input("구간 개수: "))

	while True: 
		line = input(f"구간 입력(%d): " % nbounds)
		tokens = line.split(' ')

		if len(tokens) != nbounds:
			print("ERROR: 구간 개수 불일치")
			continue
	
		for tk in tokens:
			bounds.append(int(tk))

		break

	ncount = int(input("숫자 개수(0이면 종료): "))
	if ncount == 0:
		break

	candidates = []

	for j in range(1, r + 1):
		candidates.append(j)

	numbers = []
	for i in range(ncount):
		numbers.append(random.choice(candidates))

	counts = []
	groups = []
	for a in bounds:
		counts.append(0)
		groups.append([])

	for a in numbers:
		for i in range(len(bounds)):
			if a <= bounds[i]:
				counts[i] += 1
				groups[i].append(a)
				break
	
	start = 0
	for i in range(len(bounds)):
		ratio = counts[i] / ncount * 100
		print('[%d~%d] %d개 (%4.1f%%)' % (start, bounds[i], counts[i], ratio), end=' ')
		for k in groups[i]:
			print(k, end= ' ')
		print()
		start = bounds[i] + 1
	print()

