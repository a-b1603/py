def find_errors(filename, menu):
	with open(filename, "r", encoding="utf-8") as f:
		for line in f: 
			try:
				print(line, end="")
				if menu == 1:
					continue
				if menu == 2:
					if input(): 
						break
			except Exception:
				print(f.format_exc())


m = int(input("PRINT FILE CONTEXT FIND ERROR \n(1) auto (2) direct \n>> "))
find_errors("쉘창출력.txt", m)

#시퀀스 함수 제너레이터 기말 범위

