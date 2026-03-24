# task1_alphabet.py

class Alphabet:
    # Статичні атрибути за замовчуванням — українська мова
    default_lang = 'Ua'
    default_letters = list('АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯабвгґдеєжзиіїйклмнопрстуфхцчшщьюя')

    def __init__(self, lang=None, letters=None):
        self.lang = lang if lang is not None else Alphabet.default_lang
        self.letters = letters if letters is not None else Alphabet.default_letters

    def print_alphabet(self):
        print(f"Алфавіт мови '{self.lang}':")
        print(' '.join(self.letters))

    def letters_num(self):
        return len(self.letters)

    def is_ua_lang(self, text: str) -> bool:
        ua_set = set(c.lower() for c in Alphabet.default_letters)
        text_letters = [c for c in text.lower() if c.isalpha()]
        if not text_letters:
            return False
        return all(c in ua_set for c in text_letters)


class EngAlphabet(Alphabet):
    __en_letters_num = 26

    def __init__(self):
        en_letters = list('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz')
        super().__init__(lang='En', letters=en_letters)

    def is_en_letter(self, text: str) -> bool:
        en_set = set('abcdefghijklmnopqrstuvwxyz')
        text_letters = [c for c in text.lower() if c.isalpha()]
        if not text_letters:
            return False
        return all(c in en_set for c in text_letters)

    def letters_num(self):
        return EngAlphabet.__en_letters_num

    @staticmethod
    def example() -> str:
        return "The quick brown fox jumps over the lazy dog."


# ── Тести ──────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    eng = EngAlphabet()

    print("1. Літери алфавіту:")
    eng.print_alphabet()

    print(f"\n2. Кількість букв в алфавіті: {eng.letters_num()}")

    print(f"\n3. Чи відноситься 'J' до англійського алфавіту: {eng.is_en_letter('J')}")

    ua = Alphabet()
    print(f"\n4. Чи відноситься 'Щ' до українського алфавіту: {ua.is_ua_lang('Щ')}")

    print(f"\n5. Приклад тексту англійською: {EngAlphabet.example()}")
