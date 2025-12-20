# Zadanie 3

class Property:
    def __init__(self, area, rooms: int, price, address):
        self.area = area
        self.rooms = rooms
        self.price = price
        self.address = address

    def __str__(self):
        return f'Property: {self.area} m2, {self.rooms} rooms, {self.price}, {self.address}'


class House(Property):
    def __init__(self, area, rooms: int, price, address, plot: int):
        super().__init__(area, rooms, price, address)
        self.plot = plot

    def __str__(self):
        return f'Property: {self.area} m2, {self.rooms} rooms, {self.price}, {self.address}; House: {self.plot} m2'


class Flat(Property):
    def __init__(self, area, rooms: int, price, address, floor):
        super().__init__(area, rooms, price, address)
        self.floor = floor

    def __str__(self):
        return f'Property: {self.area} m2, {self.rooms} rooms, {self.price}, {self.address}; Flat: {self.floor} floor'


h1 = House(150, 3, 20000, 'Address1', 500)
f1 = Flat(50, 2, 10000, 'Address2', 3)

print(h1)
print(f1)
