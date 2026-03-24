class Dog:
    mammal = "Ссавець"
    nature = "Дружелюбний"
    breed = "Невизначена порода"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def describe(self):
        print(f"Кличка: {self.name}, Вік: {self.age} р., Порода: {self.breed}, Характер: {self.nature}")

    def bark(self):
        print(f"{self.name}: Гав!")


class Labrador(Dog):
    nature = "Ласкавий і відданий"
    breed = "Лабрадор"

    def fetch(self):
        print(f"{self.name} приніс м'яч!")


class Husky(Dog):
    nature = "Енергійний і незалежний"
    breed = "Хаскі"

    def howl(self):
        print(f"{self.name}: Ааввуу!")


class Poodle(Dog):
    nature = "Розумний і активний"
    breed = "Пудель"

    def perform_trick(self):
        print(f"{self.name} виконує трюк!")


class Pets:
    def __init__(self):
        self.pets = []

    def add_pet(self, pet):
        self.pets.append(pet)

    def show_all(self):
        print("=== Мої домашні улюбленці ===")
        for pet in self.pets:
            pet.describe()


# Демонстрація
lab = Labrador("Бадді", 3)
husky = Husky("Снігопад", 5)
poodle = Poodle("Луї", 2)

lab.bark()
lab.fetch()
husky.bark()
husky.howl()
poodle.bark()
poodle.perform_trick()

my_pets = Pets()
my_pets.add_pet(lab)
my_pets.add_pet(husky)
my_pets.add_pet(poodle)
my_pets.show_all()