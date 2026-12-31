def celsius_to_fahrenheit(c):
    f = (c * 9 / 5) + 32
    return f

c = float(input("Enter Celsius: "))

print("Celsius to Fahrenheit:", celsius_to_fahrenheit(c))