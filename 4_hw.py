задача1
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)
rectangle1 = Rectangle(100, 100)
print(rectangle1.area())
print(rectangle1.perimeter())
rectangle2 = Rectangle(15, 30)
print(rectangle2.area())
print(rectangle2.perimeter())
rectangle3 = Rectangle(11, 90)
print(rectangle3.area())
print(rectangle3.perimeter())

задача2
class Math:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def addition(self):
        return self.a + self.b
    def multiplication(self):
        return self.a * self.b
    def division(self):
        return self.a / self.b
    def substraction(self):
        return self.a - self.b

calculator = Math(5,3)
print(calculator.addition())
print(calculator.multiplication())
print(calculator.division())
print(calculator.substraction())

задача3

class MenuButton:
    def __init__(self, text):
        self.text = text
        self.type = "Кнопка"
        self.locator = ""


    def click(self):
        return f"Клик по кнопке {self.text}"

button = MenuButton('текстовое поле')
button2 = MenuButton('флажок')
button3 = MenuButton('переключатель')
button4 = MenuButton('веб-таблицы')
button5 = MenuButton('кнопки')
button6 = MenuButton('ссылки')
button7 = MenuButton('неработающие ссылки-изображения')
button8 = MenuButton('загрузка и скачивание')
button9 = MenuButton('динамические свойства')


print(button.text)
print(button.click())
print(button2.text)
print(button2.click())

задача4
def start():
    print ('Автомобиль заведен')

def stop_car ():
    print ('Автомобиль заглушен')


class Car:
    def __init__(self, color, type, year):
        self.color = color
        self.type = type
        self.year = year

    def year(self, year):
        self.year = year
    def type(self):
       self.type = type
    def color(self):
        return self.color

car1 = Car('red', 'car', 1999)
print (car1.type)

задача5

в файле: task_9_checks:

class Checks:
    def __init__(self, loc):
        self.loc = loc
    def check_text(self):
        return self.loc

в файле: task_9_oop1:
from task_9_checks import Checks

class Input(Checks):
    def __init__(self, loc, text):
        self.loc = loc
        self.text = text

class Button(Checks):
    def __init__(self, text, loc):
        self.text = text
        self.loc = loc

class Title(Checks):
    def __init__(self, text, loc):
        self.text = text
        self.loc = loc

class Link(Checks):
    def __init__(self, text, loc):
        self.text = text
        self.loc = loc

s = Input('locator', 'input')
print (s.text)
print (s.check_text())

a = Button("Button 1", 'button')
print (a.check_text())

b = Title("Button 2", 'title')
print (b.check_text())

c = Link("Button 3", 'link')
print (c.check_text())















