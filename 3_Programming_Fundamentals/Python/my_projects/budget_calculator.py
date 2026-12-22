# Budget Calculator - Write a program that takes inputs and calculates money left each month after expenses are paid
monthly_income = float(input("what is your monthly income in £? "))
mortgage = float(input("What is your monthly mortgage payment? "))
council_tax = float(input("What is your monthly council tax payment? "))
energy_bill = float(input("What is your monthly gas and electric payment? "))
food_bill = float(input("What is your monthly food payment? "))
other_bills = float(input("Any other payments each month? "))
monthly_expenses = mortgage + council_tax + energy_bill + food_bill + other_bills
remaining_income = monthly_income - monthly_expenses
percentage_spent = (monthly_expenses / monthly_income) * 100

print(f"\nMonthly Income £{monthly_income:.2f}")
print(f"Total Expenses: £{monthly_expenses:.2f}")
print(f"Remaining Income: £{remaining_income:.2f}")
print(f"Percentage Spent: {percentage_spent:.2f}%")

if monthly_expenses > monthly_income:
    exceed = monthly_expenses - monthly_income
    print(f"\nALERT - Your expenses this month are £{monthly_expenses:.2f} - this exceeds your incoming pay of £{monthly_income:.2f} by £{exceed:.2f}\n")

if monthly_expenses == monthly_income:
    print(f"\nWARNING - Your expenses this month are £{monthly_expenses:.2f} and is equal to your pay of £{monthly_income:.2f}\n")

if monthly_expenses < monthly_income:
    under = monthly_income - monthly_expenses
    print(f"\nGOOD NEWS - Your expenses are £{monthly_expenses:.2f} and lower than your pay of £{monthly_income:.2f} by £{under:.2f}\n")