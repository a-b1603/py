// 국 영 수에 대해 3개 반복 각각 함수화 기능 함수화  
import random
import string
names = [c for c in string.ascii_lowercase][:20]
scores = [random.randint(30, 100) for _ in range(len(names))]

gr1 = [80, 60, 40, 20, 0]
gr2 = ['A', 'B', 'C', 'D', 'F']

def grade(s):
    for indx, d in enumerate(gr1):
        if s >= d:
            return gr2[indx]
    return None

for n,s in zip(names, scores):
    print(f'{n} : {s} ({(grade(s))})')


dict_s = {}



for s in scores:
    key = s // 10
    if key in dict_s:
        dict_s[key] += 1
    else:
        dict_s[key] = 1

for key in sorted(dict_s, reverse=True):
    r = key * 10
    print(f'{r:2} ~: {dict_s[key]}회')

dict_names = {}

for n, s in zip(names, scores):
    key = s // 10
    if key in dict_names:
        dict_names[key].append(n)
    else:
        dict_names[key] = [n]

print('=' * 50)
for key in sorted(dict_names, reverse=True):
    r = key * 10
    print(f'{r:2} ~: {dict_names[key]}')

dict_g = {}

for n,s in zip(names, scores):
    key = grade(s)
    if key in dict_g:
        dict_g[key].append(n)
    else:
        dict_g[key] = [n]

print('=' * 50)
for key in sorted(dict_g):
    r = key
    print(f'{r:3}~: {dict_g[key]}')

