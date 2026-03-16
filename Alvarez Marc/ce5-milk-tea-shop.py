class Customer:
    greeting = "Welcome to the Why Tea Shop!"

    def __init__(self, name, beverages, food, total):
        self.name = name
        self.beverages = beverages
        self.food = food
        self.total = total

c1 = Customer("Angelina", "Black Milk Tea", "Muffins", 235)
c2 = Customer("Tonton", "Taro Milk Tea", "Burger Overload", 270)

print(Customer.greeting)
print(f"What does {c1.name} want to drink?\n {c1.beverages}")
print(f"What does {c2.name} want to eat?\n {c1.food}")