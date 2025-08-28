# Assignment 1: Smartphone Class with Inheritance

class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def take_photo(self):
        print(f"{self.brand} {self.model} takes a photo 📸")

class SmartphoneWithStylus(Smartphone):
    def __init__(self, brand, model, storage, stylus_brand):
        super().__init__(brand, model, storage)
        self.stylus_brand = stylus_brand

    def draw(self):
        print(f"Drawing with the {self.stylus_brand} stylus on {self.model} ✏️")

phone1 = Smartphone("Apple", "iPhone 14", "128GB")
phone1.make_call("123-456-7890")
phone1.take_photo()

stylus_phone = SmartphoneWithStylus("Samsung", "Galaxy Note 20", "256GB", "S-Pen")
stylus_phone.make_call("987-654-3210")
stylus_phone.draw()

print("\n" + "-"*50 + "\n")

# Activity 2: Polymorphism with Vehicles

class Vehicle:
    def move(self):
        print("The vehicle moves.")

class Car(Vehicle):
    def move(self):
        print("Driving on the road 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying in the sky ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing on the water 🚤")

vehicles = [Car(), Plane(), Boat()]

for vehicle in vehicles:
    vehicle.move()
