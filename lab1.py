# 상품 딕셔너리: { 상품코드: [상품코드, 상품명, 가격] }

class Drink:
    count = 0
    def __init__(self, line):
        d = line.split()
        self.code = d[0]
        self.name = d[1]
        self.price = int(d[2])
        Drink.count += 1
        self.no = Drink.count

    def print(self):
        print(f"[{self.no}] {self.code} {self.name} " + f": {self.price}원")


    def discount(self, rate):
        self.price = int(self.price * (1 - rate))


def read_input(filename):
    items = {}
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            if not line: continue
            d = Drink(line)
            items[d.code] = d
    return items
        

    
# 음료에 관련된 함수들
def print_items():
    for item in items.values():
        item.print()

     
items = read_input("drinks.txt")
print_items()
print("D1 10% 할인 적용")
print(items["D1"].discount(0.1))

def main():
    items = read_input("drinks.txt")
    print_items()
    print("D1 10% 할인 적용")
    items["D1"].discount(0.1)
    items["D1"].print()

if __name__ == "__main__":
    main()