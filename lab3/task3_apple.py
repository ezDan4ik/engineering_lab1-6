# task3_apple.py

class Apple:
    states = ['Відсутнє', 'Цвітіння', 'Зелене', 'Червоне']

    # Лічильник для автоматичної нумерації
    _counter = 0

    def __init__(self):
        Apple._counter += 1
        self._index = Apple._counter
        self._state = Apple.states[0]

    def grow(self):
        current = Apple.states.index(self._state)
        if current < len(Apple.states) - 1:
            self._state = Apple.states[current + 1]

    def is_ripe(self) -> bool:
        return self._state == Apple.states[-1]

    def __repr__(self):
        return f"Apple#{self._index}({self._state})"


class AppleTree:
    def __init__(self, count: int):
        self.apples = [Apple() for _ in range(count)]

    def grow_all(self):
        for apple in self.apples:
            apple.grow()

    def all_are_ripe(self) -> bool:
        return all(a.is_ripe() for a in self.apples)

    def give_away_all(self):
        print(f"Зібрано врожай: {self.apples}")
        self.apples.clear()


class Gardener:
    def __init__(self, name: str, tree: AppleTree):
        self.name = name
        self._tree = tree

    def work(self):
        self._tree.grow_all()
        print(f"{self.name} доглядає дерево. Стан яблук: {self._tree.apples}")

    def harvest(self):
        if self._tree.all_are_ripe():
            print(f"{self.name} збирає врожай!")
            self._tree.give_away_all()
        else:
            print(f"⚠ Ще не всі яблука дозріли. Продовжуйте доглядати дерево.")

    @staticmethod
    def apple_base():
        """Довідка: кількість яблук і стадії дозрівання."""
        print("=== Довідка: стадії дозрівання яблук ===")
        print(f"Всього стадій: {len(Apple.states)}")
        for i, s in enumerate(Apple.states):
            print(f"  {i}: {s}")


# ── Тести ──────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    print("=== Окремі яблука ===")
    a1, a2, a3 = Apple(), Apple(), Apple()
    print(a1, a2, a3)

    print("\n=== Довідка по яблукам ===")
    Gardener.apple_base()

    print("\n=== Створення дерева та садівника ===")
    tree = AppleTree(count=4)
    gardener = Gardener("Василь", tree)
    print(f"Яблука на дереві: {tree.apples}")

    print("\n=== Спроба зібрати врожай ===")
    gardener.harvest()

    print("\n=== Доглядаємо дерево до повного дозрівання ===")
    while not tree.all_are_ripe():
        gardener.work()

    print("\n=== Збираємо врожай ===")
    gardener.harvest()
    print(f"Яблука після збору: {tree.apples}")
