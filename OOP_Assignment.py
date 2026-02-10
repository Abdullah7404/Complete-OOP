# Q1:
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    def start_engine(self):
        return "The Engine is Now running."
vehicle = Car("BMW", "M5", 2026)
print(vehicle.make)
print(vehicle.model)
print(vehicle.year)
print(vehicle.start_engine())

# Q2:
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def introduce(self):
        return f"My name is {self.name} and I am {self.age} years old."
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
    def introduce(self):
        return f"My name is {self.name} and I am {self.age} years old and My reg no is {self.student_id}"
classes = Student("Abdullah", 22, 886)
print(classes.name)
print(classes.age)
print(classes.student_id)
print(classes.introduce())

# Q3:
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance
        self.__password = "Admin786"
    def deposit(self, amount):
        self.amount = amount
        user = input("Enter the passkey to deposit: ")
        if user == self.__password:
            self.__balance += amount
        else:
            print("Access Denied!")
        return self.__balance
    def withdraw(self, money):
        self.money = money
        user = input("Enter the passkey to deposit: ")
        if user == self.__password:
            self.__balance -= money
        else:
            print("Access Denied!")
        return self.__balance
    def get_balance(self):
        return self.__balance
banking = BankAccount(1000)
print(banking.deposit(1000))

# Q4:
class Shape:
    def area(self):
        return 0
class Rectangle(Shape):
    def __init__(self, lenght, width):
        self.lenght = lenght
        self.width = width
    def area(self):
        a = self.lenght * self.width
        return a
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        a = 3.14 * self.radius * self.radius
        return a
shape1 = Rectangle(2, 4)
shape2 = Circle(3)
list1 = [shape1, shape2]
for i in list1:
    print(i.area())

# # Q5:
class Temperature:
    def __init__(self, celsius):
        self.__celsius = celsius
    
    @property
    def get_fahrenheit(self):
        fahn = (self.__celsius * 1.8) + 32
        return fahn
    @staticmethod
    def is_valid_temperature(temp):
        if temp > -273.5:
            print("its a realistic temperature.")
        else:
            print("Shut Up!")
    def check(self):
        return self.__celsius
checking = Temperature(40)
print(checking.get_fahrenheit)
print(Temperature.is_valid_temperature(104))
print(checking.check())









class Distance:
    def __init__(self, meter):
        self.meter = meter
    @property
    def set_value(self):
        km = self.meter / 1000
        return km
    @staticmethod
    def check(dis):
        return dis > 0
bult = Distance(1500)
print(bult.set_value)
print(Distance.check(1.5))



class Product:
    def __init__(self, price):
        self.price = price
    @property
    def discounted_price(self):
        return self.price * 0.90
    @staticmethod
    def is_expensive(price):
        if price >5000:
            return True
pro = Product(4000)
print(pro.discounted_price)
print(Product.is_expensive(6000))