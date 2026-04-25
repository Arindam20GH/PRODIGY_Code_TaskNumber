def celsius_to_others(c):
    f = (c * 9/5) + 32
    k = c + 273.15
    return f, k

def fahrenheit_to_others(f):
    c = (f - 32) * 5/9
    k = c + 273.15
    return c, k

def kelvin_to_others(k):
    c = k - 273.15
    f = (c * 9/5) + 32
    return c, f


print("Temperature Conversion Program")
print("Choose input unit:")
print("1. Celsius")
print("2. Fahrenheit")
print("3. Kelvin")

choice = input("Enter choice (1/2/3): ")

temp = float(input("Enter temperature value: "))

if choice == '1':
    f, k = celsius_to_others(temp)
    print(f"\nCelsius: {temp}°C")
    print(f"Fahrenheit: {f:.2f}°F")
    print(f"Kelvin: {k:.2f}K")

elif choice == '2':
    c, k = fahrenheit_to_others(temp)
    print(f"\nFahrenheit: {temp}°F")
    print(f"Celsius: {c:.2f}°C")
    print(f"Kelvin: {k:.2f}K")

elif choice == '3':
    c, f = kelvin_to_others(temp)
    print(f"\nKelvin: {temp}K")
    print(f"Celsius: {c:.2f}°C")
    print(f"Fahrenheit: {f:.2f}°F")

else:
    print("Invalid choice. Please run again.")