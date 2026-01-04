class TaxiRide:
    def __init__(self, rate_per_km):
        self.rate_per_km = rate_per_km   
        self.distance = 0                 
        self.fare = 0                    

    def calculate_fare(self, distance):
        self.distance = distance
        self.fare = self.distance * self.rate_per_km

    def print_receipt(self):
        print("=== PARAGON ZA PRZEJAZD TAKSÓWKĄ ===")
        print(f"Odległość:      {self.distance} km")
        print(f"Stawka za km:   {self.rate_per_km} €")
        print(f"Opłata całkowita: {self.fare} €")
        print("=====================================")
        print()

def main():
    przejazd1 = TaxiRide(rate_per_km=2.5)   
    przejazd2 = TaxiRide(rate_per_km=3.0)   

    przejazd1.calculate_fare(12)   
    przejazd2.calculate_fare(8)   

    przejazd1.print_receipt()
    przejazd2.print_receipt()

if __name__ == "__main__":
    main()