# Klasa C obsługująca sektory stadionu
class C:
    def __init__(self, sectors):
        self.sectors = sectors

    def m1(self, s, n):
        # Ustawia nową wartość lub dodaje nowy sektor
        self.sectors[s] = n

    def m2(self, s):
        total = 0
        for letter in s:
            # Sprawdza czy sektor istnieje, żeby nie było błędu
            if letter in self.sectors:
                total += self.sectors[letter]
        return total


my_stadium = C({"A": 120, "D": 150, "G": 90, "K": 110})

my_stadium.m1("G", 130)
print(my_stadium.m2("GD"))   
print(my_stadium.m2("KEJ"))  