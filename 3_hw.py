#задача 2
def max (a,b):
    if a > b:
        print(a)
    else:
        print(b)

max(3,7)

#задача 3
def difference (a,b):
    if (a - b) == 135:
        print('yes')
    else:
        print('no')

difference(136,1)

#задача 4
def time_of_year (a):
    if a == 3 or a == 4 or a == 5:
        print('spring')
    elif a == 6 or a == 7 or a == 8:
        print('summer')
    elif a == 9 or a == 10 or a == 11:
        print('autumn')
    elif a == 12 or a == 1 or a == 2:
        print('winter')
    else:
        print('error')

time_of_year(13)

#задача 5
def num (a, b, c):
    if a > 10 and b > 10 and c > 10:
        print('yes')
    else:
        print('no')

num (20,50,7)

#задача 6
def nums (a: list):
    num1 = 0
    for b in a:
        if b > 0:
            num1 += 1
    print(num1)

nums([20,-50,7, 8, 3])



#задача 7
def days1(years, months) -> int:
    days = months * 29 + years * 365
    return days

print (days1(3, 20))
