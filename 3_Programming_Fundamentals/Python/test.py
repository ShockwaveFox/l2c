# (f - 32) * 5 / 9
fahrenheit = int(input("Please input temperature in Fahrenheit: "))
celsius = ((fahrenheit - 32) * 5 / 9)

if celsius > 0:
    print(f"{fahrenheit} degrees Fahrenheit equals {celsius} degrees Celsius ")

if celsius < 0:
    print(f"{fahrenheit} degrees Fahrenheit equals {celsius} degrees Celsius ")
    print("Brr! Its cold in here!")

if celsius == 0:
    print(f"{fahrenheit} degrees Fahrenheit equals {celsius} degrees Celsius ")