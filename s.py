def print_freq(line, worldlist, n):
	print(f'[{n}] {wordlist} {line.count(wordlist)}회')
	


wordlist = input('단어 여러개: ').split()
line = input('입력 한줄: ')
for i in range(len(wordlist)):
	print_freq(line, wordlist[i], i)

