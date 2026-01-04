# Klasa obsługująca konto bankowe
class BankAccount:
    def __init__(self, number):
        self.number = number
        self.balance = 0.0

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds on the account")
        else:
            self.balance -= amount

    def display_info(self):
        formatted_bal = f"{self.balance:.2f}".replace('.', ',')
        print(f"Bank Account No: {self.number}")
        print(f"Balance: PLN {formatted_bal}")

# Główny program
acc = BankAccount("12 3456 5555 9090 1111 0000 7722")

acc.display_info()

acc.deposit(25.30)
acc.display_info()

acc.withdraw(31.70)
acc.display_info()

acc.withdraw(14)
acc.display_info()