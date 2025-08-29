# Base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB")

# Derived class (Inheritance)
class SmartphonePro(Smartphone):
    def __init__(self, brand, model, storage, camera_quality):
        super().__init__(brand, model, storage)   # Call parent constructor
        self.camera_quality = camera_quality

    # New method
    def take_photo(self):
        print(f"{self.brand} {self.model} takes a {self.camera_quality} photo ")

# Create objects
phone1 = Smartphone("Samsung", "Galaxy S22", 128)
phone2 = SmartphonePro("Apple", "iPhone 14 Pro", 256, "48MP")

phone1.info()
phone1.call("0712345678")

phone2.info()
phone2.take_photo()
