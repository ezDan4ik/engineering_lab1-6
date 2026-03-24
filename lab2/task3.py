class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.speed = 0

    def accelerate(self):
        self.speed += 5

    def brake(self):
        self.speed = max(0, self.speed - 5)

    def get_speed(self):
        return self.speed


# Демонстрація
car = Car("Toyota", "Camry", 2022)

print("Розгін:")
for _ in range(5):
    car.accelerate()
    print(f"  Швидкість: {car.get_speed()} км/г")

print("Гальмування:")
for _ in range(5):
    car.brake()
    print(f"  Швидкість: {car.get_speed()} км/г")