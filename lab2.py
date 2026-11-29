
class A:
    story = "내가 만든 스토리"
    
    def __init__(self, s="없음"):
        self.mystory = s
        
    def show(self):
        if self.mystory == "없음":
            print(A.story)
        else:
            print(self.mystory)

a = A("오늘 또 하나의 성취")
b = A()
a.show()
b.show()
    
