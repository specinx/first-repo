
#!/usr/bin/python3

class Alphabet:

    def __init__(self, lang, letters):
        self.lang = lang
        self.letters = letters

    def print(self):

        print(" ".join(self.letters))

    def letters_num(self):

        return len(self.letters)


class EngAlphabet(Alphabet):

    _letters_num = 26

    def __init__(self):

        super().__init__("En", list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"))

    def is_en_letter(self, letter):

        return len(letter) == 1 and letter.upper() in self.letters

    def letters_num(self):

        return EngAlphabet._letters_num

    @staticmethod
    def example():

        return "For Teltonika equipment, the administration interface varies depending on the product line, however, for networking equipment (routers, gateways, and access points), a modern web-based panel is used, running on the RutOS operating system (which is built on the OpenWrt kernel). For GPS trackers, a separate utility—Teltonika—is used."

#Tests

if __name__ == "__main__":

    eng = EngAlphabet()

    eng.print()

    print(f"Кількість літер: {eng.letters_num()}")

    print(f"Літера 'F' належить англійському алфавіту: {eng.is_en_letter('F')}")

    print(f"Літера 'Щ' належить англійському алфавіту: {eng.is_en_letter('Щ')}")

    print(f"Приклад тексту: {EngAlphabet.example()}")