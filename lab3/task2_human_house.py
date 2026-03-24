# task2_human_house.py

class House:
    def __init__(self, area=100.0, price=50000.0):
        self._area = area
        self._price = price

    def final_price(self, discount: float) -> float:
        """Повертає ціну з урахуванням знижки (discount у відсотках)."""
        return self._price * (1 - discount / 100)

    def __repr__(self):
        return f"House(area={self._area}м², price={self._price}$)"


class SmallHouse(House):
    def __init__(self, price=20000.0):
        super().__init__(area=40.0, price=price)

    def __repr__(self):
        return f"SmallHouse(area={self._area}м², price={self._price}$)"


class Human:
    default_name = 'Невідомий'
    default_age = 0

    def __init__(self, name: str, age: int, money: float = 0.0, house: House = None):
        self.name = name
        self.age = age
        self.__money = money
        self.__house = house

    def info(self):
        print(f"Ім'я: {self.name}")
        print(f"Вік:  {self.age}")
        print(f"Гроші: {self.__money}$")
        print(f"Будинок: {self.__house}")

    @staticmethod
    def default_info():
        print(f"Ім'я за замовчуванням: {Human.default_name}")
        print(f"Вік за замовчуванням:  {Human.default_age}")

    def __make_deal(self, house: House, price: float):
        self.__money -= price
        self.__house = house

    def earn_money(self, amount: float):
        self.__money += amount
        print(f"{self.name} заробив {amount}$. Баланс: {self.__money}$")

    def buy_house(self, house: House, discount: float = 10.0):
        price = house.final_price(discount)
        if self.__money < price:
            print(f"⚠ Недостатньо коштів! Потрібно {price:.2f}$, є лише {self.__money:.2f}$")
        else:
            self.__make_deal(house, price)
            print(f"{self.name} купив {house} за {price:.2f}$ (знижка {discount}%)")


# ── Тести ──────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    print("=== Довідковий метод ===")
    Human.default_info()

    print("\n=== Створення людини ===")
    person = Human(name="Олег", age=35, money=5000.0)
    person.info()

    print("\n=== Створення SmallHouse ===")
    sh = SmallHouse(price=25000.0)
    print(sh)

    print("\n=== Спроба купити будинок (мало грошей) ===")
    person.buy_house(sh)

    print("\n=== Заробляємо гроші ===")
    person.earn_money(30000.0)

    print("\n=== Купуємо будинок ===")
    person.buy_house(sh)

    print("\n=== Стан після покупки ===")
    person.info()
