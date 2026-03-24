class Bank:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Поповнено на {amount}. Баланс: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Недостатньо коштів.")
        else:
            self.balance -= amount
            print(f"Знято {amount}. Баланс: {self.balance}")

    def view_balance(self):
        print(f"Поточний баланс: {self.balance}")


# Демонстрація
account = Bank(1000)
account.view_balance()
account.deposit(500)
account.withdraw(200)
account.withdraw(2000)
account.view_balance()