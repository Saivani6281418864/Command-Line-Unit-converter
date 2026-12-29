print("WELCOME TO UNIT CONVERTER")

print("1. Kilometers to Miles")
print("2. Celsius to Fahrenheit")
print("3. Kilograms to Pounds")
def km_to_miles(km):
    return km * 0.621371
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32
def kg_to_pounds(kg):
    return kg * 2.20462
print(celsius_to_fahrenheit(25))
print(kg_to_pounds(5))
choice = input("Enter your choice (1-3): ")

if choice == "1":
    km = float(input("Enter kilometers: "))
    result = km_to_miles(km)
    print("Miles:", round(result, 2))

elif choice == "2":
    celsius = float(input("Enter Celsius: "))
    result = celsius_to_fahrenheit(celsius)
    print("Fahrenheit:", round(result, 2))

elif choice == "3":
    kg = float(input("Enter kilograms: "))
    result = kg_to_pounds(kg)
    print("Pounds:", round(result, 2))

try:
    choice = input("Enter your choice (1-3): ")

    if choice == "":
        raise ValueError("Input cannot be empty")

    elif choice == "1":
        km = float(input("Enter kilometers: "))
        result = km_to_miles(km)
        print("Miles:", round(result, 2))

    elif choice == "2":
        celsius = float(input("Enter Celsius: "))
        result = celsius_to_fahrenheit(celsius)
        print("Fahrenheit:", round(result, 2))

    elif choice == "3":
        kg = float(input("Enter kilograms: "))
        result = kg_to_pounds(kg)
        print("Pounds:", round(result, 2))

    else:
        raise ValueError("Invalid menu option")

except ValueError as e:
    print("Error:", e)