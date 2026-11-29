

def to369(n):
	if n % 3 == 0 or any(d in str(n) for d in '369'):
		return '□'
	return n

while True:
	N = int(input("끝값:"))
	gensquare = (x*x for x in range(100000))
	
	print([next(to369(gensquare)) for _ in range(N)])
	

