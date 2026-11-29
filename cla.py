class A:
    score: int
    story: str

    def fa():
        print("a function")

a = A()
a.score = 100
a.story = "aaaaa story"

print(a.story)
print(a.__dict__)
