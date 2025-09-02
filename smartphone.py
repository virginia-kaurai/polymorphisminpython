# Base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    def show_details(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB")

    def feature(self):
        print("This smartphone can make calls and browse the internet.")


# Derived class
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, refresh_rate):
        super().__init__(brand, model, storage)  # call parent constructor
        self.refresh_rate = refresh_rate

    # Override method (polymorphism)
    def feature(self):
        print(f"This gaming phone has a {self.refresh_rate}Hz display for smooth gaming!")


# Test
phone1 = Smartphone("Samsung", "Galaxy S22", 128)
phone2 = GamingPhone("Asus", "ROG Phone 6", 256, 144)

phone1.show_details()
phone1.feature()

print()

phone2.show_details()
phone2.feature()
