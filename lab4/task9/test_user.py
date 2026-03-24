"""
Тести для класів User, Privileges і Admin (Завдання 9 з Л.Р. №8)
Запуск: python test_users.py  або  python -m unittest test_users -v
"""

import unittest
import unittest.mock
import sys
import os
from io import StringIO

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from user import User
from admin import Admin, Privileges


class TestUserInit(unittest.TestCase):
    """Тести ініціалізації класу User"""

    def setUp(self):
        self.user = User("Іван", "Петренко", "ivan@mail.com", "ivan_p")

    def test_first_name(self):
        self.assertEqual(self.user.first_name, "Іван")

    def test_last_name(self):
        self.assertEqual(self.user.last_name, "Петренко")

    def test_email(self):
        self.assertEqual(self.user.email, "ivan@mail.com")

    def test_nickname(self):
        self.assertEqual(self.user.nickname, "ivan_p")

    def test_newsletter_default_false(self):
        self.assertFalse(self.user.newsletter)

    def test_newsletter_true(self):
        u = User("Олена", "Коваль", "olena@mail.com", "lena_k", newsletter=True)
        self.assertTrue(u.newsletter)

    def test_login_attempts_initial_zero(self):
        self.assertEqual(self.user.login_attempts, 0)

    def test_instances_independent(self):
        u1 = User("A", "B", "a@b.com", "ab")
        u2 = User("C", "D", "c@d.com", "cd")
        u1.login_attempts = 5
        self.assertEqual(u2.login_attempts, 0)


class TestUserOutputMethods(unittest.TestCase):
    """Тести describe_user і greeting_user"""

    def setUp(self):
        self.user = User("Іван", "Петренко", "ivan@mail.com", "ivan_p")

    def _capture(self, method):
        buf = StringIO()
        with unittest.mock.patch('sys.stdout', buf):
            method()
        return buf.getvalue()

    def test_describe_user_first_name(self):
        out = self._capture(self.user.describe_user)
        self.assertIn("Іван", out)

    def test_describe_user_last_name(self):
        out = self._capture(self.user.describe_user)
        self.assertIn("Петренко", out)

    def test_describe_user_nickname(self):
        out = self._capture(self.user.describe_user)
        self.assertIn("ivan_p", out)

    def test_describe_user_email(self):
        out = self._capture(self.user.describe_user)
        self.assertIn("ivan@mail.com", out)

    def test_greeting_user_contains_name(self):
        out = self._capture(self.user.greeting_user)
        self.assertIn("Іван", out)

    def test_greeting_user_not_empty(self):
        out = self._capture(self.user.greeting_user)
        self.assertTrue(out.strip())

    def test_multiple_users_output(self):
        users = [
            User("Тарас", "Шевченко", "t@ua.com", "taras"),
            User("Леся", "Українка", "l@ua.com", "lesya"),
        ]
        buf = StringIO()
        with unittest.mock.patch('sys.stdout', buf):
            for u in users:
                u.describe_user()
                u.greeting_user()
        out = buf.getvalue()
        self.assertIn("Тарас", out)
        self.assertIn("Леся", out)


class TestLoginAttempts(unittest.TestCase):
    """Тести login_attempts"""

    def setUp(self):
        self.user = User("Іван", "Петренко", "ivan@mail.com", "ivan_p")

    def test_increment_once(self):
        self.user.increment_login_attempts()
        self.assertEqual(self.user.login_attempts, 1)

    def test_increment_three_times(self):
        for _ in range(3):
            self.user.increment_login_attempts()
        self.assertEqual(self.user.login_attempts, 3)

    def test_increment_five_times(self):
        for _ in range(5):
            self.user.increment_login_attempts()
        self.assertEqual(self.user.login_attempts, 5)

    def test_reset_from_nonzero(self):
        for _ in range(4):
            self.user.increment_login_attempts()
        self.user.reset_login_attempts()
        self.assertEqual(self.user.login_attempts, 0)

    def test_reset_from_zero(self):
        self.user.reset_login_attempts()
        self.assertEqual(self.user.login_attempts, 0)

    def test_increment_after_reset(self):
        for _ in range(3):
            self.user.increment_login_attempts()
        self.user.reset_login_attempts()
        self.user.increment_login_attempts()
        self.assertEqual(self.user.login_attempts, 1)

    def test_large_increment(self):
        for _ in range(1000):
            self.user.increment_login_attempts()
        self.assertEqual(self.user.login_attempts, 1000)


class TestPrivileges(unittest.TestCase):
    """Тести класу Privileges"""

    def setUp(self):
        self.priv = Privileges([
            "Allowed to add message",
            "Allowed to delete users",
            "Allowed to ban users",
        ])

    def test_privileges_stored(self):
        self.assertIn("Allowed to add message", self.priv.privileges)
        self.assertIn("Allowed to delete users", self.priv.privileges)
        self.assertIn("Allowed to ban users", self.priv.privileges)

    def test_privileges_length(self):
        self.assertEqual(len(self.priv.privileges), 3)

    def test_default_empty_privileges(self):
        p = Privileges()
        self.assertEqual(p.privileges, [])

    def test_show_privileges_output(self):
        buf = StringIO()
        with unittest.mock.patch('sys.stdout', buf):
            self.priv.show_privileges()
        out = buf.getvalue()
        self.assertIn("Allowed to add message", out)
        self.assertIn("Allowed to delete users", out)
        self.assertIn("Allowed to ban users", out)

    def test_show_privileges_empty_no_exception(self):
        p = Privileges()
        try:
            buf = StringIO()
            with unittest.mock.patch('sys.stdout', buf):
                p.show_privileges()
        except Exception as e:
            self.fail(f"show_privileges() raised {e} unexpectedly")

    def test_mutable_default_not_shared(self):
        p1 = Privileges()
        p2 = Privileges()
        p1.privileges.append("extra")
        self.assertNotIn("extra", p2.privileges)

    def test_privileges_is_list(self):
        self.assertIsInstance(self.priv.privileges, list)


class TestAdmin(unittest.TestCase):
    """Тести класу Admin"""

    def setUp(self):
        self.admin = Admin("Марія", "Адміненко", "admin@site.com", "superadmin")

    def _capture(self, method):
        buf = StringIO()
        with unittest.mock.patch('sys.stdout', buf):
            method()
        return buf.getvalue()

    # --- Успадкування від User ---
    def test_admin_is_subclass_of_user(self):
        self.assertTrue(issubclass(Admin, User))

    def test_admin_isinstance_user(self):
        self.assertIsInstance(self.admin, User)

    def test_inherits_first_name(self):
        self.assertEqual(self.admin.first_name, "Марія")

    def test_inherits_last_name(self):
        self.assertEqual(self.admin.last_name, "Адміненко")

    def test_inherits_email(self):
        self.assertEqual(self.admin.email, "admin@site.com")

    def test_inherits_nickname(self):
        self.assertEqual(self.admin.nickname, "superadmin")

    def test_inherits_login_attempts_zero(self):
        self.assertEqual(self.admin.login_attempts, 0)

    # --- Атрибут priv ---
    def test_has_priv_attribute(self):
        self.assertTrue(hasattr(self.admin, "priv"))

    def test_priv_is_privileges_instance(self):
        self.assertIsInstance(self.admin.priv, Privileges)

    def test_priv_is_not_empty(self):
        self.assertGreater(len(self.admin.priv.privileges), 0)

    def test_default_privileges_content(self):
        self.assertIn("Allowed to add message", self.admin.priv.privileges)
        self.assertIn("Allowed to delete users", self.admin.priv.privileges)
        self.assertIn("Allowed to ban users", self.admin.priv.privileges)

    def test_show_privileges_output(self):
        out = self._capture(self.admin.priv.show_privileges)
        self.assertIn("Allowed to add message", out)

    # --- Успадковані методи User ---
    def test_inherits_increment_login(self):
        self.admin.increment_login_attempts()
        self.assertEqual(self.admin.login_attempts, 1)

    def test_inherits_reset_login(self):
        self.admin.increment_login_attempts()
        self.admin.reset_login_attempts()
        self.assertEqual(self.admin.login_attempts, 0)

    def test_inherits_describe_user(self):
        out = self._capture(self.admin.describe_user)
        self.assertIn("Марія", out)

    def test_inherits_greeting_user(self):
        out = self._capture(self.admin.greeting_user)
        self.assertIn("Марія", out)

    # --- Незалежність екземплярів ---
    def test_two_admins_independent_privileges(self):
        a1 = Admin("A", "B", "a@b.com", "ab")
        a2 = Admin("C", "D", "c@d.com", "cd")
        a1.priv.privileges.append("custom")
        self.assertNotIn("custom", a2.priv.privileges)

    def test_two_admins_independent_login_attempts(self):
        a1 = Admin("A", "B", "a@b.com", "ab")
        a2 = Admin("C", "D", "c@d.com", "cd")
        a1.increment_login_attempts()
        self.assertEqual(a2.login_attempts, 0)


class TestEdgeCases(unittest.TestCase):
    """Граничні випадки"""

    def test_user_empty_strings(self):
        u = User("", "", "", "")
        self.assertEqual(u.first_name, "")

    def test_user_unicode_names(self):
        u = User("Ярослав", "Мудрий", "y@ua.com", "yaroslav")
        self.assertEqual(u.first_name, "Ярослав")

    def test_user_long_email(self):
        long_email = "a" * 100 + "@example.com"
        u = User("Test", "User", long_email, "test")
        self.assertEqual(u.email, long_email)

    def test_privileges_with_single_item(self):
        p = Privileges(["Only one"])
        self.assertEqual(len(p.privileges), 1)

    def test_admin_with_custom_privileges(self):
        a = Admin("X", "Y", "x@y.com", "xy")
        a.priv.privileges = ["Custom priv"]
        buf = StringIO()
        with unittest.mock.patch('sys.stdout', buf):
            a.priv.show_privileges()
        self.assertIn("Custom priv", buf.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)