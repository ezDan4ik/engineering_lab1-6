# admin.py
from user import User


class Privileges:
    def __init__(self, privileges=None):
        self.privileges = privileges or []

    def show_privileges(self):
        print("Привілеї адміністратора:")
        for p in self.privileges:
            print(f"  - {p}")


class Admin(User):
    def __init__(self, first_name, last_name, email, nickname):
        super().__init__(first_name, last_name, email, nickname)
        self.priv = Privileges([
            "Allowed to add message",
            "Allowed to delete users",
            "Allowed to ban users",
        ])