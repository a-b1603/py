import random 

w = 0
cw = 0
d = 0

while True:
	user = int(input("(1)가위 (2)바위 (3)보(기타)종료 "))
	com = random.randint(1, 3)

	if user > 3 or user < 1:
		break;	
	if com == 1:
		print("컴퓨터 가위 vs", end="")
	elif com == 2:
		print("컴퓨터 바위 vs", end="")
	else:
		print("컴퓨터 보 vs", end="")	
	
	if user == 1:
		print(" 사용자 가위")
	elif com == 2:
		print(" 사용자 가위")
	else:
		print(" 사용자 보")
	
	if user == com:
		print("=> 비김")
		d += 1

	elif (user == 1 and com == 3) or \
	   (user == 2 and com == 1) or \
	   (user == 3 and com == 2):
		print("=> 사용자 승")
		w += 1
	else:
		print("=> 컴퓨터 승")
		cw += 1

	


print("게임 종료")

print("사용자 ", w, "승", d, "무", cw , "패")

if cw > w:
	print("컴퓨터 승")
if w == cw:
	print("무승부")
if w > cw:
	print("사용자 승")
