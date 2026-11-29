import random
import string

def gen_scores():
    return [[random.randint(10, 100)
                for _ in range(3)] for _ in range(10)]

def get_first(s3):
    return s3[0]

def avg(s3):
    return sum(s3)/len(s3)

def mmax(s3):
    return max(s3)

def print_list(scores, key=None, reversed=True):
    
    for s3 in scores:
        print(f'{s3} ({avg(s3):.1f})')



s3list = gen_scores()
print(s3list)

while True:
    menu = int(input('(1)원본순출력 (2)국어점수순출력\n' + '(3) 평균순출력(4) 최대값순출력(0) 종료'))

    match menu:
        case 1:
            print_list(s3list)
        case 2:
            print_list(sorted(s3list), key=get_first, reversed=True)
        case 3:
            print_list(sorted(s3list), key=avg, reversed=True)
        case 4:
            print_list(sorted(s3list, key=mmax, reverse=True))

    if menu == 0: break
