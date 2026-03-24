import random

class Coin:
    def __init__(self):
        self.sideup = random.choice(['heads', 'tails'])

    def toss(self):
        self.sideup = random.choice(['heads', 'tails'])

    def __str__(self):
        return self.sideup


# Демонстрація — 10 підкидань
coin = Coin()
n = 10
print(f"Результати {n} підкидань монети:")
for i in range(1, n + 1):
    coin.toss()
    print(f"  Підкидання {i}: {coin}")