# Temperature Conversion Program
# ProDigy Infotech - Task 01

print("===================================")
print("     Temperature Converter")
print("===================================")

temperature = float(input("Enter temperature: "))
unit = input("Enter unit (C/F/K): ").strip().upper()

if unit == "C":
    fahrenheit = (temperature * 9 / 5) + 32
    kelvin = temperature + 273.15

    print("\nConverted Temperature:")
    print(f"Fahrenheit: {fahrenheit:.2f} °F")
    print(f"Kelvin: {kelvin:.2f} K")

elif unit == "F":
    celsius = (temperature - 32) * 5 / 9
    kelvin = (temperature - 32) * 5 / 9 + 273.15

    print("\nConverted Temperature:")
    print(f"Celsius: {celsius:.2f} °C")
    print(f"Kelvin: {kelvin:.2f} K")

elif unit == "K":
    celsius = temperature - 273.15
    fahrenheit = (temperature - 273.15) * 9 / 5 + 32

    print("\nConverted Temperature:")
    print(f"Celsius: {celsius:.2f} °C")
    print(f"Fahrenheit: {fahrenheit:.2f} °F")

else:
    print("Invalid unit! Please enter C, F, or K.")