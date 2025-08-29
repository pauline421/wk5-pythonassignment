# Object Orinted Programming
class Food:
    def __init__(self, name, price, taste):
        self.name = name
        self.price = price
        self.taste = taste

    def describe(self):
        return f"{self.name} is {self.price} shillings and tastes {self.taste}."
    def eat(self):
        return f"You are eating {self.name}."
class Fruit(Food):
    def __init__(self, name,price, taste, season):
        super().__init__(name, price, taste)
        self.season = season
    def describe(self):
        return f"{self.name} is a fruit, best in {self.season}, costs {self.calories} shillings and tastes {self.taste}."
class Snack(Food):
    def __init__(self, name, price, taste, quantity):
        super().__init__(name, price, taste)
        self.quantity = quantity
    def describe(self):
        return f"{self.name} is a snack that costs {self.price} shillings, tastes {self.taste}, and its quantity is {self.quantity}, kilograms"

class Vehicle:
    def move(self):
        pass
class Car(Vehicle):
    def move(self):
        return "The car is driving on the road"
class Plane(Vehicle):
    def move(self):
        return "The plane is flying in the sky"
class Train(Vehicle):
    def move(self):
        return "The train is moving on the railway line."
Food1 = Food("Nyama choma", 1500, "delicious")
print(Food1)
print(Food1.describe())
print(Food1.eat())
