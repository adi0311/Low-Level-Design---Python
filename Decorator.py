from abc import ABC, abstractmethod

class Pizza(ABC):
    @abstractmethod
    def total_price(self):
        pass

class MargheritaPizza(Pizza):
    def __init__(self, base_price):
        self.base_price = base_price
    
    def total_price(self):
        return self.base_price

class PizzaDecorator(Pizza):
    def __init__(self, decorated_pizza):
        self.decorated_pizza = decorated_pizza

    def total_price(self):
        return self.decorated_pizza.total_price()

class MushroomToppings(PizzaDecorator):
    def total_price(self):
        # print(self.decorated_pizza)
        return self.decorated_pizza.total_price() + 5

class ChickenToppings(PizzaDecorator):
    def total_price(self):
        return self.decorated_pizza.total_price() + 10


margherita_pizza = MargheritaPizza(50)
mushroom_topped_margherita_pizza = MushroomToppings(margherita_pizza)
# print(mushroom_topped_margherita_pizza)
print("Mushroom Topped", mushroom_topped_margherita_pizza.total_price())
chicken_and_mushcroom_topped_margherita_pizza = ChickenToppings(mushroom_topped_margherita_pizza)
print("Chicken and Mushroom Topped", chicken_and_mushcroom_topped_margherita_pizza.total_price())
chicken_toppped_margherita_pizza = ChickenToppings(margherita_pizza)
print("Chicken Topped", chicken_toppped_margherita_pizza.total_price())
