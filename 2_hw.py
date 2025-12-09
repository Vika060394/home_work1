задача 1
def task_1():
    a: int = 2
    b: float = 3.3
    c: str = 'test'
    d: list = [1,2,3]
    e: bool = True

    print(type(a))
    print(type(b))
    print(type(c))
    print(type(d))
    print(type(e))

task_1()

задача 2
def task_2(a=[1,2,3,5,8,13,21]) -> int:
    print (a[0:2])

task_2()
d. Последовательность Фибоначчи

задача 3
def task_3(a: str = 4) -> str:
    return a * a
 
print(task_3())
