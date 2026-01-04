# Definicja klasy termometru
import random

class Thermometer:
    def __init__(self):
        self.is_on = False
        self.temp = 0.0

    def turn_on(self):
        print("Turning on...")
        self.is_on = True

    def turn_off(self):
        print("Turning off...")
        self.is_on = False

    def measure(self):
        if self.is_on:
            # Losowanie liczby od 34.0 do 42.0
            number = random.uniform(34.0, 42.0)
            self.temp = round(number, 1)

    def display(self):
        if self.is_on:
            print(f"Temperature: {self.temp}C", end=" ")
            
            # Sprawdzenie warunków
            if self.temp >= 41.0:
                print("CRITICAL TEMPERATURE!!")
            elif self.temp >= 37.0:
                print("(fever)")
            else:
                print("") # Nowa linia
        else:
            print("Thermometer is off.")