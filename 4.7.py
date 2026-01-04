# Klasa do obliczeń statystycznych na zbiorze liczb
import statistics

class Statistics:
    def __init__(self):
        self.numbers = []

    def add(self, number):
        self.numbers.append(number)

    def display_all(self):
        print("Numbers:", *self.numbers)

    def print_stats(self):
        if not self.numbers:
            print("No numbers to analyze.")
            return

        
        greatest = max(self.numbers)
        smallest = min(self.numbers)
        arithmetic_mean = statistics.mean(self.numbers)
        median_val = statistics.median(self.numbers)

        
        print(f"Min: {smallest}")
        print(f"Max: {greatest}")
        print(f"Arithmetic Mean: {arithmetic_mean}")
        print(f"Median: {median_val}")


stats = Statistics()

stats.add(12)
stats.add(37)
stats.add(6)
stats.add(9)
stats.add(17)

stats.display_all()

stats.print_stats()