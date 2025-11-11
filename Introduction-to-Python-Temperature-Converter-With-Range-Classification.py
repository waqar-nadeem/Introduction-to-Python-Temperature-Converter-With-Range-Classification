temperature_celsius = float(input("Enter temperature in Celsius: "))
if temperature_celsius < 10:
    print("It’s Cold.")
elif temperature_celsius <= 30:
    print("It’s Moderate.")
else:
    print("It’s Hot.")
