class Phone:
    def __init__(self):
        self.wlaczony = False
        self.bateria = 100
        self.zablokowany = True

    def wlacz(self):
        self.wlaczony = True

    def wylacz(self):
        self.wlaczony = False

    def odblokuj(self):
        self.zablokowany = False

# Tworzymy telefon
telefon = Phone()

# Używamy
telefon.wlacz()
telefon.odblokuj()

# Pokazujemy stan
print("Włączony:", telefon.wlaczony)
print("Bateria:", telefon.bateria, "%")
print("Zablokowany:", telefon.zablokowany)