#level-1 task-2 : temperature converter

# Simple temperature converter

temp = float(input("Enter temperature value: "))
unit = input("Enter unit (C or F): ")

if unit.upper() == 'C':
    result = (temp * 9/5) + 32
    print("Temperature in Fahrenheit:", result)
elif unit.upper() == 'F':
    result = (temp - 32) * 5/9
    print("Temperature in Celsius:", result)
else:
    print("Invalid unit. Please enter C or F.")
