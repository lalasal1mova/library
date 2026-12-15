class Car:
    def __init__(self, brand, model, fuel_capasity):
        self.brand = brand
        self.model = model
        self.fuel_capasity = fuel_capasity
        self.fuel = 0
        self.odometer = 0

    def refuels(self, liters):
        if (self.fuel + liters) <= self.fuel_capasity:
            self.fuel += liters

        else:
            self.fuel = self.fuel_capasity
            return f"{self.fuel + liters - self.fuel_capasity} litr artiq qaldi"

    def drive(self, km):
        drive_fuel = (km / 100) * 8

        if drive_fuel <= self.fuel:
            self.fuel -= drive_fuel
            self.odometer += km

        else:
            possible_km = (self.fuel / 8) * 100
            self.odometer += possible_km
            self.fuel = 0

            return f"Yanacaq bitdi, {possible_km:.1f} km gedildi"

    def info(self):
        print(f"Marka: {self.brand}\nModel: {self.model}\nYanacaq: {self.fuel}\nYurus: {self.odometer}")


car1 = Car("BMW", "F30", 50)

car1.refuels(40)
car1.drive(300)
car1.info()