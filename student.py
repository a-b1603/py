class Student:
    def __init__(self, num, name, major, grade):
        self.num = num
        self.name = name
        self.major = major
        self.grade = grade

    def info(self):
        return f'[{self.num}] {self.name} {self.major} {self.grade}학년'


students = {}

with open('students.txt', 'r', encoding='utf-8') as f:
    for line in f:
        data = line.split()
        num = data[0]
        name = data[1]
        major = data[2]
        grade = data[3]

        students[num] = Student(num, name, major, grade)

#debug
print(f"{students.values()}")
while True:
    menu = int(input('(1) 전체출력 (2) 검색 (3) 추가 (4) 삭제 (0) 종료 '))

    if menu == 1:
        for st in students.values():
            print(st.info())

    elif menu == 2:
        while True:
            keyword = input('검색키워드: ')

            if keyword == 'end':
                break
            # values() 로 값추출 students 리스트 값 하니씩 인덱싱 
            for st in students.values():
                if (keyword in st.num or keyword in st.name or keyword in st.major or keyword in st.grade):
                    print(st.info())

    elif menu == 3:
        data = input('추가할 학생 정보:').split()

        num = data[0]
        name = data[1]
        major = data[2]
        grade = data[3]

        students[num] = Student(num, name, major, grade)

    elif menu == 4:
        n = input('삭제할 학생 학번: ')
        if n in students:
            name = students[num].name
            del students[num]
            print(f'{name} 학생이 삭제되었습니다.')
        else:
            print('해당 학번의 삭생이 없습니다.')

    elif menu == 0:
        break
