
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9


def celsius_to_kelvin(celsius):
    return celsius + 273.15


def kelvin_to_celsius(kelvin):
    return kelvin - 273.15


print("===== TEMPERATURE CONVERTER =====")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")
print("3. Celsius to Kelvin")
print("4. Kelvin to Celsius")

choice = int(input("Enter Your Choice: "))

if choice == 1:
    temp = float(input("Enter Temperature in Celsius: "))
    result = celsius_to_fahrenheit(temp)
    print("Temperature in Fahrenheit:", result)

elif choice == 2:
    temp = float(input("Enter Temperature in Fahrenheit: "))
    result = fahrenheit_to_celsius(temp)
    print("Temperature in Celsius:", result)

elif choice == 3:
    temp = float(input("Enter Temperature in Celsius: "))
    result = celsius_to_kelvin(temp)
    print("Temperature in Kelvin:", result)

elif choice == 4:
    temp = float(input("Enter Temperature in Kelvin: "))
    if temp < 0:
        print("Kelvin cannot be negative!")
    else:
        result = kelvin_to_celsius(temp)
        print("Temperature in Celsius:", result)

else:
    print("Invalid Choice!")
