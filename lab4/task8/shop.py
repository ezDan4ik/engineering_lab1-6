# shop.py — модуль з класом Shop

class Shop:
    def __init__(self, shop_name, store_type, number_of_units=0):
        self.shop_name = shop_name
        self.store_type = store_type
        self.number_of_units = number_of_units

    def describe_shop(self):
        print(f"Магазин: {self.shop_name}, Тип: {self.store_type}")

    def open_shop(self):
        print(f"Онлайн-магазин '{self.shop_name}' відкритий!")

    def set_number_of_units(self, n):
        self.number_of_units = n
        print(f"Кількість видів товару встановлено: {self.number_of_units}")

    def increment_number_of_units(self, delta):
        self.number_of_units += delta
        print(f"Кількість видів товару збільшено на {delta}: {self.number_of_units}")


class Discount(Shop):
    def __init__(self, shop_name, store_type, discount_products=None):
        super().__init__(shop_name, store_type)
        self.discount_products = discount_products or []

    def get_discounts_products(self):
        print(f"Товари зі знижкою в '{self.shop_name}':")
        for p in self.discount_products:
            print(f"  - {p}")