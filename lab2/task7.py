class DecimalToRoman:
    _vals = [
        (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
        (100,  'C'), (90, 'XC'), (50,  'L'), (40,  'XL'),
        (10,   'X'), (9,  'IX'), (5,   'V'), (4,   'IV'), (1, 'I')
    ]

    def convert(self, number):
        if not (1 <= number <= 3999):
            raise ValueError("Число має бути від 1 до 3999")
        result = ''
        for value, numeral in self._vals:
            while number >= value:
                result += numeral
                number -= value
        return result


class RomanToDecimal:
    _map = {'I': 1, 'V': 5, 'X': 10, 'L': 50,
            'C': 100, 'D': 500, 'M': 1000}

    def convert(self, roman):
        roman = roman.upper()
        result = 0
        prev = 0
        for ch in reversed(roman):
            val = self._map.get(ch)
            if val is None:
                raise ValueError(f"Невідомий символ: {ch}")
            if val < prev:
                result -= val
            else:
                result += val
            prev = val
        return result


# Демонстрація
d2r = DecimalToRoman()
r2d = RomanToDecimal()

for num in [1, 4, 9, 42, 1994, 2024, 3999]:
    roman = d2r.convert(num)
    back = r2d.convert(roman)
    print(f"{num:5} → {roman:15} → {back}")