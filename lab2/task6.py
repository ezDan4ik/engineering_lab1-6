class ShortNameError(ValueError):
    def __init__(self, name):
        self.name = name
        super().__init__(f"Помилка: ім'я '{name}' містить лише {len(name)} символів — це менше 10.")


def check_name(name):
    if len(name) < 10:
        raise ShortNameError(name)


# Демонстрація
for test_name in ["Аня", "Олександрина"]:
    try:
        check_name(test_name)
        print(f"Ім'я '{test_name}' прийнято.")
    except ShortNameError as e:
        print(e)