class Car:

    def __init__(self, brand, model, color, speed):
        self.brand = brand
        self.model = model
        self.color = color
        self.speed = speed

    def display_details(self):
        print("Car Brand:", self.brand)
        print("Car Model:", self.model)
        print("Car Color:", self.color)
        print("Current Speed:", self.speed, "km/h")

    def accelerate(self, amount):
        self.speed = self.speed + amount
        print("Car Accelerated!")

    def brake(self, amount):
        if amount <= self.speed:
            self.speed = self.speed - amount
            print("Car Slowed Down!")
        else:
            self.speed = 0
            print("Car Stopped!")

    def show_speed(self):
        print("Current Speed:", self.speed, "km/h")



car1 = Car("BMW", "M4", "Black", 60)
car2 = Car("Toyota", "Fortuner", "White", 40)


print("Car 1 Details:")
car1.display_details()

car1.accelerate(30)
car1.show_speed()

car1.brake(20)
car1.show_speed()



print("\nCar 2 Details:")
car2.display_details()
