import datetime
import csv


# ========================
# Завдання 1: Клас Person
# ========================

class Person:
    def __init__(self, surname, first_name, birth_date, nickname=None):
        self.surname = surname
        self.first_name = first_name
        self.nickname = nickname

        # Якщо birth_date передано як рядок — конвертуємо у datetime.date
        if isinstance(birth_date, str):
            parts = birth_date.split("-")
            year = int(parts[0])
            month = int(parts[1])
            day = int(parts[2])
            self.birth_date = datetime.date(year, month, day)
        elif isinstance(birth_date, datetime.date):
            self.birth_date = birth_date
        else:
            raise ValueError("birth_date має бути рядком 'YYYY-MM-DD' або об'єктом datetime.date")

    def get_age(self):
        """Повертає вік у повних роках як рядок."""
        today = datetime.date.today()
        age = today.year - self.birth_date.year
        # Якщо день народження ще не настав у цьому році — відніmaємо 1
        if (today.month, today.day) < (self.birth_date.month, self.birth_date.day):
            age -= 1
        return str(age)

    def get_fullname(self):
        """Повертає повне ім'я: прізвище + ім'я."""
        return f"{self.surname} {self.first_name}"


# ========================
# Завдання 2: modifier
# ========================

def modifier(filename):
    """
    Читає CSV-файл, створює об'єкти Person,
    додає колонку fullname після колонки name,
    додає колонку age в кінець,
    та перезаписує файл.

    Очікуваний формат CSV (з заголовком):
    surname,name,nickname,birth_date   або
    surname,name,birth_date            (без nickname)
    """
    with open(filename, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        original_fieldnames = reader.fieldnames
        rows = list(reader)

    persons = []
    for row in rows:
        surname = row.get("surname", "")
        first_name = row.get("name", "")
        nickname = row.get("nickname", None)
        birth_date = row.get("birth_date", "")
        person = Person(surname=surname, first_name=first_name,
                        birth_date=birth_date, nickname=nickname)
        persons.append(person)

    # Побудова нового списку колонок:
    # після "name" вставляємо "fullname", в кінець — "age"
    new_fieldnames = []
    for field in original_fieldnames:
        new_fieldnames.append(field)
        if field == "name":
            new_fieldnames.append("fullname")
    new_fieldnames.append("age")

    # Додаємо нові дані до рядків
    for row, person in zip(rows, persons):
        row["fullname"] = person.get_fullname()
        row["age"] = person.get_age()

    # Перезаписуємо файл
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=new_fieldnames)
        writer.writeheader()
        writer.writerows(rows)


# ========================
# Демонстрація / тест
# ========================

if __name__ == "__main__":
    # --- Тест класу Person ---
    p1 = Person("Шевченко", "Тарас", "1814-03-09", nickname="Кобзар")
    print(f"Повне ім'я: {p1.get_fullname()}")
    print(f"Вік: {p1.get_age()} років")
    print(f"Псевдонім: {p1.nickname}")
    print()

    p2 = Person("Франко", "Іван", datetime.date(1856, 8, 27))
    print(f"Повне ім'я: {p2.get_fullname()}")
    print(f"Вік: {p2.get_age()} років")
    print()

    # --- Тест функції modifier ---
    import os

    test_file = "contacts.csv"
    # Створюємо тестовий файл
    with open(test_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["surname", "name", "nickname", "birth_date"])
        writer.writerow(["Шевченко", "Тарас", "Кобзар", "1814-03-09"])
        writer.writerow(["Франко", "Іван", "", "1856-08-27"])
        writer.writerow(["Леся", "Українка", "Лариса", "1871-02-25"])

    print("Файл до modifier:")
    with open(test_file, encoding="utf-8") as f:
        print(f.read())

    modifier(test_file)

    print("Файл після modifier:")
    with open(test_file, encoding="utf-8") as f:
        print(f.read())