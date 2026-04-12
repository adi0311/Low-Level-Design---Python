from abc import ABC, abstractmethod

class Item:
    def __init__(self, id_value: int, price: int):
        self.id = id_value
        self.price = price
        self.quantity = 1

class Cart:
    def __init__(self):
        self.items = {}
    
    def add_item(self, item: Item):
        if item.id in self.items:
            self.items[item.id].quantity += 1
        else:
            self.items[item.id] = item

class Discount(ABC):
    @abstractmethod
    def apply(self):
        return

class BaseItemPrice(Discount):
    def __init__(self, item: Item):
        self.item = item
    
    def apply(self):
        return self.item.price * self.item.quantity

class BaseCartPrice(Discount):
    def __init__(self, cart: Cart):
        self.cart = cart
    
    def apply(self):
        return sum([item.price * item.quantity for item in self.cart.items.values()])

class BasePrice(Discount):
    def __init__(self, price: int):
        self.price = price
    
    def apply(self):
        return self.price

class DiscountDecorator(Discount):
    def __init__(self, item: Discount):
        self.wrapped_discount = item
    
    def apply(self):
        return self.wrapped_discount.apply()

class PercentDiscountDecorator(DiscountDecorator):
    def __init__(self, discount: Discount, discount_perc: int):
        super().__init__(discount)
        self.discount_perc = discount_perc
    
    def apply(self):
        return (100 - self.discount_perc) * self.wrapped_discount.apply() // 100

class FlatDiscountDecorator(DiscountDecorator):
    def __init__(self, discount: Discount, discount_value: int):
        super().__init__(discount)
        self.discount_value = discount_value
    
    def apply(self):
        return max(0, self.wrapped_discount.apply() - self.discount_value)

class DiscountChecker:
    def __init__(self, discount_map):
        self.discount_map = discount_map
    
    def check_discounts_on_item(self, item: Item):
        if item.id not in self.discount_map:
            return []
        return self.discount_map[item.id]
    
    def check_discount_on_cart(self, cart: Cart):
        # We can use strategy pattern here to derive more type of cart discount logic.
        # Keeping it simple for now.
        if len(cart.items) > 2:
            return [(FlatDiscountDecorator, 100)]
        return []

class BillGenerator:
    def apply_item_discounts(self, discounts: list[tuple[type[Discount], int]], item: Item):
        if not discounts:
            return item.price
        item_pipeline = BaseItemPrice(item)
        for discount, value in discounts:
            item_pipeline = discount(item_pipeline, value)
        return item_pipeline.apply()
    
    def apply_cart_discounts(self, discounts: list[tuple[type[Discount], int]], total_item_amount: int):
        if not discounts:
            return total_item_amount
        cart_pipeline = BasePrice(total_item_amount)
        for discount, value in discounts:
            cart_pipeline = discount(cart_pipeline, value)
        return cart_pipeline.apply()

    def get_price(self, cart: Cart, discount_checker: DiscountChecker):
        sub_total = 0
        for item in cart.items.values():
            discounts = discount_checker.check_discounts_on_item(item)
            sub_total += self.apply_item_discounts(discounts, item)
        cart_discounts = discount_checker.check_discount_on_cart(cart)
        return self.apply_cart_discounts(cart_discounts, sub_total)





discount_checker = DiscountChecker(
    {
        0: [(PercentDiscountDecorator, 10), (PercentDiscountDecorator, 5)]
    }
)

class Phone(Item):
    def __init__(self, id_value, price):
        super().__init__(id_value, price)

class Ring(Item):
    def __init__(self, id_value, price):
        super().__init__(id_value, price)

class Monitor(Item):
    def __init__(self, id_value, price):
        super().__init__(id_value, price)


my_cart = Cart()
phone, ring, monitor = Phone(0, 1000000), Ring(1, 100), Monitor(2, 10000)
my_cart.add_item(phone)
my_cart.add_item(ring)
my_cart.add_item(ring)
my_cart.add_item(ring)
my_cart.add_item(monitor)

bill_generator = BillGenerator()
print("Total payable:", bill_generator.get_price(my_cart, discount_checker))
