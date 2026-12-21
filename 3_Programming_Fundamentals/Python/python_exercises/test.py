from math import sqrt

a = int(input("Please give value a: "))
b = int(input("Please give value b: "))
c = int(input("Please give value c: "))

x1 = (-b + sqrt(b**2 - 4*a*c))/(2*a)
x2 = (-b - sqrt(b**2 - 4*a*c))/(2*a)

print(f"The roots are {x1} and {x2}")