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