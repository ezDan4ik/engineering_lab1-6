class Buffer:
    def __init__(self):
        self._data = []

    def add(self, *a):
        self._data.extend(a)
        while len(self._data) >= 5:
            five = self._data[:5]
            print(f"Сума п'ятірки {five} = {sum(five)}")
            self._data = self._data[5:]

    def get_current_part(self):
        return list(self._data)


# Демонстрація
buf = Buffer()
buf.add(1, 2, 3)           # 3 елементи — мало
buf.add(4, 5, 6, 7, 8, 9)  # додаємо 6 → разом 9 → виведе 2 п'ятірки, залишок 4
buf.add(10, 11)             # разом 6 → виведе ще одну п'ятірку, залишок 1
print("Залишок у буфері:", buf.get_current_part())