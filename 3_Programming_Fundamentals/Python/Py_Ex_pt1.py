# Ex 1 - Emoticon - write a program to print an emoticon
print(":-)")

# Ex 2 - Fix the code - print the names in alphabetical order
print("Aapo")
print("Eero")
print("Juhani")
print("Lauri")
print("Simeoni")
print("Timo")
print("Tuomas")

# Ex 3 - Row your boat - print the lines correctly with punctuation
print ("Row, row, row your boat,")
print ("Gently down the stream.")
print ("Merrily, merrily, merrily, merrily,")
print ("Life is but a dream.")

# Ex 4 - Minutes in a year - write a program to calculate the minutes in a year
print (60 * 24 * 365)

# Ex 5 - Print some code - print out the print command
print ("(print'Hello there!')")

# Ex 6 - Name twice - print their name twice
name = input("What is your name? ")
print (name)
print (name)

# Ex 7 - Name and exclamation marks - print twice with exclamation marks
name = input("What is your name? ")
print ("!" + name + "!" + name + "!")

# Ex 8 - Name and address - ask for name and address and print info out
first_Name = input('What is your first name? ')
surname = input('What is your surname? ')
address = input('What is your address? ')
city = input('What city do you live in and postcode? ')
print (first_Name + ' ' + surname) 
print (address)
print (city)

# Ex 9 - Utterances - ask for inputs and print them out
part1 = input("The 1st part: ")
part2 = input("The 1st part: ")
part3 = input("The 1st part: ")
print(part1 + '-' + part2 + '-' + part3 + '!')

# Ex 10 - Story - user input to write a story
name = input('Please type in a name' )
year = input('Please type in a year')
print (name + ' is a valiant knight, born in the year ' + year + '. One morning ' + name + ' woke up to an awful racket: a dragon was approaching the village. Only ' + name + ' could save the village\'s residents.')

# Ex 11 - Extra Space - formatting with variables and f strings
name = "Tim Tester"
age = 20
skill1 = "python"
level1 = "beginner"
skill2 = "java"
level2 = "veteran"
skill3 = "programming"
level3 = "semiprofessional"
lower = 2000
upper = 3000

print(f"my name is {name}, I am {age} years old\n")
print("my skills are")
print(f" - {skill1} ({level1})")
print(f" - {skill2} ({level2})")
print(f" - {skill3} ({level3})\n")
print(f"I am looking for a job with a salary of {lower}-{upper} euros per month")

# Ex 12 - Arithmetics - maths calculations with interchangable variables
x = 27
y = 15

sum1=(x+y)
sum2=(x-y)
sum3=(x*y)
sum4=(x/y)

print(f"{x} + {y} = {sum1}")
print(f"{x} - {y} = {sum2}")
print(f"{x} * {y} = {sum3}")
print(f"{x} / {y} = {sum4}")

# Ex 13 - Print a single line - make all prints fit onto a single line
print(5, end="")
print(" + ", end="")
print(8, end="")
print(" - ", end="")
print(4, end="")
print(" = ", end="")
print(5 + 8 - 4, end="")

# Ex 14 - Times five - ask a user for a number and times it by 5
number = int(input("Please type in a number. "))
calculation = (number * 5)

print(f"{number} times 5 is {calculation}")

# Ex 15 - Name and Age - ask name and age and calculate age
name = input("What is your name? ")
year = int(input("What year were you born? "))
calculation_2 = (2021 - year)

print(f"Hi {name}, you will be {calculation_2} years old at the end of the year 2021 ")

# Ex 16 - Seconds in a day - ask users for number of days, calculate total seconds for number of days
seconds = int(60 * 60 * 24)
days = int(input("How many days? "))
seconds_in_days = int(days * seconds)

print(f"Seconds in that many days: {seconds_in_days}")

# Ex 17 - Product - ask for 3 numbers and multiply by each other
number1 = int(input("Please type in the first number: "))
number2 = int(input("Please type in the second number: "))
number3 = int(input("Please type in the third number: "))

product = number1 * number2 * number3

print("The product is", product)

# Ex 18 - Sum and Product - ask for 2 numbers then add and multiply them
number1 = int(input("Number1: "))
number2 = int(input("Number2: "))

sum = number1 + number2
product = number1 * number2

print(f"The sum of the numbers: {sum}")
print(f"The product of the numbers: {product}")

# Ex 19 - Sum and Mean - ask for 4 numbers and calculate the sum and mean of them
number1 = int(input("Enter Number 1: "))
number2 = int(input("Enter Number 2: "))
number3 = int(input("Enter Number 3: "))
number4 = int(input("Enter Number 4: "))

sum = number1 + number2 + number3 + number4
mean = sum / 4

print(f"Number 1:{number1:}")
print(f"Number 2:{number2:}")
print(f"Number 3:{number3:}")
print(f"Number 4:{number4:}")

print(f"The sum of the numbers is {sum} and the mean is {mean}")

# Ex 20 - food expenditure - take input and calculate
cafe = int(input("How many times a week do you eat at the student cafeteria? "))
lunch = float(input("The price of a typical student lunch? "))
groceries = float(input("How much money do you spend on groceries in a week? "))

daily = ((cafe * lunch) + groceries) / 7
weekly = (cafe * lunch) + groceries

print()
print("Average food expenditure:")
print(f"Daily: {daily} euros")
print(f"Weekly: {weekly} euros")

# COME BACK TO THIS ONE #
# Ex 21 - Students in Groups - ask for numbers of students and divide into specified group sizes
students = int(input("How many students on the course? "))
groups = int(input("Desired group size? "))

number_of_groups = students // groups

print(f"Number of groups formed: {number_of_groups}")

# Ex 22 - Orwell - print Orwell if the number is 1984, do nothing if not
year = int(input('Please enter a year: '))

if year == 1984:
    print('Orwell')

# Ex 23 - Absolute value - ask for a number - if less than zero multiply by -1
number = int(input("Please input a number: "))
multiplier = int(-1)

if number < 0:
    total = number * multiplier
    print(f"The absolute value of this number is {total}")
if number == 0:
    print(f"The absolute value of this number is {number}")
if number > 0:
    print(f"The absolute value of this number is {number}")

# Ex 24 - Soup or no soup - ask for a name and number of portions - if name is Jerry do nothing
name = input("Please tell me your name: ")

if name == "Jerry":
    print("Next please!")

if name != 'Jerry':
   portions = int(input("How many portions of soup? "))
   cost = float(5.90)
   total = float(portions * cost)
   print(f"The total cost is {total}")
   print("Next please!")

# 25 - Order of magnitude - ask for a number and compare if it is smaller or bigger than other numbers
number = int(input("Please type in a number: "))

if number < 1000:
    print("This number is smaller than 1000")

if number < 100:
    print("This number is smaller than 100")

if number < 10:
    print("This number is smaller than 10")

print("Thank you!")

# Ex 26 - Calculator - ask a user for 2 numbers and an operator - if add, multiply or subtract calculate - other wise do nothing
number1 = int(input("Please type first number: "))
number2 = int(input("Please type second number: "))
operation = input("Please input an operation: ")

if operation == "add":
    answer = (number1 + number2)
    print(f"{number1} + {number2} = {answer}")

if operation == "multiply":
    answer = (number1 * number2)
    print(f"{number1} * {number2} = {answer}")

if operation == "subtract":
    answer = (number1 - number2)
    print(f"{number1} - {number2} = {answer}")

# Ex 27 - Temperatures - Ask for temperature in Fahrenheit and convert to Celsius. If its below 0 in celcius, print out message
# (f - 32) * 5 / 9
fahrenheit = int(input("Please input temperature in Fahrenheit: "))
celsius = ((fahrenheit - 32) * 5 / 9)

if celsius > 0:
    print(f"{fahrenheit} degrees Fahrenheit equals {celsius} degrees Celsius ")

if celsius < 0:
    print(f"{fahrenheit} degrees Fahrenheit equals {celsius} degrees Celsius ")
    print("Brr! It's cold in here!")

if celsius == 0:
    print(f"{fahrenheit} degrees Fahrenheit equals {celsius} degrees Celsius ")

# Ex 28 - Daily Wages - ask for hourly wage, hours worked  and day of week. Print out daily wages (wage x hours) - Sundays are doubled.
hourly_Wage = float(input("What is your hourly wage? "))
hours_Worked = int(input("How many hours have you worked? "))
day = input("What day of the week have you worked? ")
daily_Wages = (hourly_Wage * hours_Worked)
sunday_Hourly = (hourly_Wage * 2)
sunday_Daily = (daily_Wages * 2)

if day == "Sunday":
   print(f"Daily Wages: {sunday_Daily} euros")

if day != "Sunday":
   print(f"Daily Wages: {daily_Wages} euros")

# Ex 29 - Loyalty Bonus - Fix the code to properly calculate the 10 or 15% bonus for customers with less or more than 100 points on their card
# Fix the program
points = int(input("How many points are on your card? "))
if points < 100:
    points *= 1.1
    print("Your bonus is 10 %")

if points >= 100:
    points *= 1.15
    print("Your bonus is 15 %")

print("You now have", points, "points")
# Solution - ONLY SOLVED WITH HELP FROM CO-PILOT
points = int(input("How many points on card? "))

if points < 100:
    bonus = 1.1
    print("Your bonus is 10%")

if points >= 100:
    bonus = 1.15
    print("Your bonus is 15%")

total = points * bonus

print(f"You have {total} points ")
# A variable holding the bonus value for 10% or 15% for each "if" statement was added - then depending which "if" statement was True, the points variable was multiplied
# against a bonus variable and stored in a total variable to be printed back on screen.
# This ensures that both "if" statements are evaluated first to choose the correct bonus before calculating the final points total and bonus %.

# Ex 30 - Ask for tomorrows weather and suggest clothing. Suggestions should change based on celsius temp (20, 15, 5) and if theres rain.
print("What is the weather forecast tomorrow? ")
temperature = int( input("What is the temperature tomorrow? "))
rain = input("Is it due to rain tomorrow? ")

if temperature >= 20:
    print("Wear jeans and a T-shirt")

if temperature <= 20:
    print("Wear jeans and a T-shirt")
    print("I recommend a jumper as well")

if temperature <= 10:
    print("Wear jeans and a T-shirt")
    print("I recommend a jumper as well")
    print("Take a jacket with you")

if temperature <= 5:
    print("Wear jeans and a T-shirt")
    print("Make it a warm coat, actually")
    print("I think gloves are in order")

if rain == "yes":
    print("Don't forget your umbrella!")

# Ex 30 - write a program that asks for values and solves a quadratic equation of the form ax²+bx+c
# VERY confusing exercise - dont understand the maths question fully and example was very unclear
from math import sqrt

a = int(input("Please give value a: "))
b = int(input("Please give value b: "))
c = int(input("Please give value c: "))

x1 = (-b + sqrt(b**2 - 4*a*c))/(2*a)
x2 = (-b - sqrt(b**2 - 4*a*c))/(2*a)

print(f"The roots are {x1} and {x2}")