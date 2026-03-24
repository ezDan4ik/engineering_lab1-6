"""
Тести для класів Shop і Discount (Завдання 8 з Л.Р. №8)
Запуск: python test_shop.py  або  python -m unittest test_shop -v
"""

import unittest
import unittest.mock
import sys
import os
from io import StringIO

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shop import Shop, Discount


class TestShopInit(unittest.TestCase):
    """Тести ініціалізації класу Shop"""

    def setUp(self):
        self.shop = Shop("TechZone", "Електроніка")

    def test_shop_name(self):
        """shop_name зберігається правильно"""
        self.assertEqual(self.shop.shop_name, "TechZone")

    def test_store_type(self):
        """store_type зберігається правильно"""
        self.assertEqual(self.shop.store_type, "Електроніка")

    def test_default_number_of_units(self):
        """number_of_units за замовчуванням дорівнює 0"""
        self.assertEqual(self.shop.number_of_units, 0)

    def test_custom_number_of_units(self):
        """number_of_units можна задати під час створення"""
        shop = Shop("BookWorld", "Книги", number_of_units=50)
        self.assertEqual(shop.number_of_units, 50)

    def test_multiple_instances_are_independent(self):
        """Різні екземпляри не поділяють стан"""
        s1 = Shop("Shop A", "Тип A")
        s2 = Shop("Shop B", "Тип B")
        s1.number_of_units = 100
        self.assertEqual(s2.number_of_units, 0)


class TestShopOutputMethods(unittest.TestCase):
    """Тести методів describe_shop і open_shop"""

    def setUp(self):
        self.shop = Shop("TechZone", "Електроніка")

    def _capture(self, method, *args):
        """Допоміжний метод: перехоплює stdout виклику method(*args)"""
        buf = StringIO()
        with unittest.mock.patch('sys.stdout', buf):
            method(*args)
        return buf.getvalue()

    def test_describe_shop_contains_name(self):
        out = self._capture(self.shop.describe_shop)
        self.assertIn("TechZone", out)

    def test_describe_shop_contains_type(self):
        out = self._capture(self.shop.describe_shop)
        self.assertIn("Електроніка", out)

    def test_open_shop_contains_name(self):
        out = self._capture(self.shop.open_shop)
        self.assertIn("TechZone", out)

    def test_open_shop_not_empty(self):
        out = self._capture(self.shop.open_shop)
        self.assertTrue(out.strip())

    def test_describe_three_instances(self):
        shops = [
            Shop("BookWorld", "Книги"),
            Shop("FashionHub", "Одяг"),
            Shop("GadgetStore", "Гаджети"),
        ]
        buf = StringIO()
        with unittest.mock.patch('sys.stdout', buf):
            for s in shops:
                s.describe_shop()
        out = buf.getvalue()
        self.assertIn("BookWorld", out)
        self.assertIn("FashionHub", out)
        self.assertIn("GadgetStore", out)


class TestShopUnits(unittest.TestCase):
    """Тести управління кількістю товарів"""

    def setUp(self):
        self.shop = Shop("TestShop", "Тест")

    def test_set_number_of_units(self):
        self.shop.set_number_of_units(200)
        self.assertEqual(self.shop.number_of_units, 200)

    def test_set_overwrites_previous(self):
        self.shop.set_number_of_units(100)
        self.shop.set_number_of_units(999)
        self.assertEqual(self.shop.number_of_units, 999)

    def test_set_to_zero(self):
        self.shop.set_number_of_units(50)
        self.shop.set_number_of_units(0)
        self.assertEqual(self.shop.number_of_units, 0)

    def test_increment_adds_delta(self):
        self.shop.number_of_units = 100
        self.shop.increment_number_of_units(30)
        self.assertEqual(self.shop.number_of_units, 130)

    def test_increment_from_zero(self):
        self.shop.increment_number_of_units(10)
        self.assertEqual(self.shop.number_of_units, 10)

    def test_increment_multiple_times(self):
        for _ in range(3):
            self.shop.increment_number_of_units(5)
        self.assertEqual(self.shop.number_of_units, 15)

    def test_set_then_increment(self):
        self.shop.set_number_of_units(50)
        self.shop.increment_number_of_units(25)
        self.assertEqual(self.shop.number_of_units, 75)

    def test_set_prints_value(self):
        buf = StringIO()
        with unittest.mock.patch('sys.stdout', buf):
            self.shop.set_number_of_units(77)
        self.assertIn("77", buf.getvalue())

    def test_increment_prints_something(self):
        buf = StringIO()
        with unittest.mock.patch('sys.stdout', buf):
            self.shop.increment_number_of_units(33)
        self.assertIn("33", buf.getvalue())

    def test_increment_negative_delta(self):
        self.shop.set_number_of_units(100)
        self.shop.increment_number_of_units(-20)
        self.assertEqual(self.shop.number_of_units, 80)

    def test_large_number(self):
        self.shop.set_number_of_units(10_000_000)
        self.assertEqual(self.shop.number_of_units, 10_000_000)


class TestDiscount(unittest.TestCase):
    """Тести класу Discount"""

    def setUp(self):
        self.d = Discount("SaleShop", "Одяг", ["Куртка", "Штани", "Кросівки"])

    def _capture(self, method, *args):
        buf = StringIO()
        with unittest.mock.patch('sys.stdout', buf):
            method(*args)
        return buf.getvalue()

    # --- Спадкування ---
    def test_is_subclass_of_shop(self):
        self.assertTrue(issubclass(Discount, Shop))

    def test_isinstance_of_shop(self):
        self.assertIsInstance(self.d, Shop)

    def test_inherits_shop_name(self):
        self.assertEqual(self.d.shop_name, "SaleShop")

    def test_inherits_store_type(self):
        self.assertEqual(self.d.store_type, "Одяг")

    def test_default_number_of_units(self):
        self.assertEqual(self.d.number_of_units, 0)

    # --- discount_products ---
    def test_discount_products_stored(self):
        self.assertEqual(self.d.discount_products, ["Куртка", "Штани", "Кросівки"])

    def test_default_empty_products(self):
        d = Discount("EmptyShop", "Тест")
        self.assertEqual(d.discount_products, [])

    def test_get_discounts_products_output(self):
        out = self._capture(self.d.get_discounts_products)
        self.assertIn("Куртка", out)
        self.assertIn("Штани", out)
        self.assertIn("Кросівки", out)

    def test_get_discounts_products_empty_no_exception(self):
        d = Discount("EmptyShop", "Тест")
        try:
            self._capture(d.get_discounts_products)
        except Exception as e:
            self.fail(f"get_discounts_products() raised {e} unexpectedly")

    # --- Успадковані методи ---
    def test_inherits_describe_shop(self):
        out = self._capture(self.d.describe_shop)
        self.assertIn("SaleShop", out)

    def test_inherits_open_shop(self):
        out = self._capture(self.d.open_shop)
        self.assertIn("SaleShop", out)

    def test_inherits_set_number_of_units(self):
        self.d.set_number_of_units(10)
        self.assertEqual(self.d.number_of_units, 10)

    def test_inherits_increment_number_of_units(self):
        self.d.set_number_of_units(10)
        self.d.increment_number_of_units(5)
        self.assertEqual(self.d.number_of_units, 15)

    # --- Mutable default ---
    def test_mutable_default_not_shared(self):
        d1 = Discount("D1", "T1")
        d2 = Discount("D2", "T2")
        d1.discount_products.append("X")
        self.assertNotIn("X", d2.discount_products)

    def test_two_instances_independent(self):
        d1 = Discount("Shop1", "Тип1", ["Товар A"])
        d2 = Discount("Shop2", "Тип2", ["Товар B"])
        self.assertNotEqual(d1.discount_products, d2.discount_products)


if __name__ == "__main__":
    unittest.main(verbosity=2)