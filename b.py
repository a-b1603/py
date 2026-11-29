nums = [66, 87, 93, 79, 89]
daystr= '월화수목금'
days = [(x, daystr[x % 5 - 1]) for x in nums]
print(days)
