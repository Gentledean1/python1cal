# class Soldier:
#     def __init__(self, name, rank):
#         self.name = name
#         self.rank = rank

#     def salut(self):
#         print(f'salute!! I am {self.name}, am a {self.rank}.')

# Soldier1 = Soldier('Nnamdi', 'Maj')
# Soldier2 = Soldier('Declan', 'Col')
# Soldier3 = Soldier('Hope', 'Brig. Gen')
# Soldier4 = Soldier('Dean', 'Lt. Gen')

# Soldier1.salut()
# Soldier2.salut()
# Soldier3.salut()
# Soldier4.salut()


# class toyota:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model

#     def name(self):
#         print(f'name! Toyota {self.brand}, {self.model}')

# toyota1 = toyota('corolla', '2003')
# toyota2 = toyota('corona', '2005')
# toyota3 = toyota('seiana', '2024')

# toyota1.name()
# toyota2.name()
# toyota3.name()

class car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def description(self):
        return f'This car is {self.brand} {self.model} car, made in {self.year}'

car1 = car('Toyota', 'Corolla', 2002)
car2 = car('Honda', 'Civic', 2025)

print(car1.description())
print(car2.description())