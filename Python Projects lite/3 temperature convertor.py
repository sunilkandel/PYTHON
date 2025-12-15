# TEMPERATURE CONVERTOR

unit = input("Is this temperature celsius and fahrenheit (C/F): ")


if unit == "C":
    temp = float(input("Enter a temperature in Celsius: "))
    result = round((temp*9)/5 + 32, 3)
    print(f"{temp}° Celsius in Fahrenheit is: {result}°F")
    
elif unit == "F":
    temp = float(input("Enter a temperature in Fahrenheit: "))
    result = round((temp-32) *5/9, 3)
    print(f"{temp}° Fahrenheit in Celsius is: {result}°C")
    
else:
    print(f"{unit} is invalid unit of measurement!!")