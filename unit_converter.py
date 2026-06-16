print("===== UNIT CONVERTER =====")

print("1. Kilometers to Meters")
print("2. Celsius to Fahrenheit")
print("3. Kilograms to Grams")

choice = int(input("Enter your choice (1-3): "))

if choice == 1:
    km = float(input("Enter kilometers: "))
    meters = km * 1000
    print("Meters =", meters)

elif choice == 2:
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print("Fahrenheit =", fahrenheit)

elif choice == 3:
    kg = float(input("Enter kilograms: "))
    grams = kg * 1000
    print("Grams =", grams)

else:
    print("Invalid Choice!")