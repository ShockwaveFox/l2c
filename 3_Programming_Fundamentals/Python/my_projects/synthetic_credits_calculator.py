# Ex 31 - write a program that takes inputs and estimates synthetic monitoring executions and credit consumption
monitor_name = input("What is the monitor name? ")
runs_in_minutes = int(input("How often in minutes does the monitor run? "))
job_run_locations = int(input("How many locations do the monitors run from? "))
locations = int(input("How many locations are monitored? "))
monitor_steps = int(input("How many steps does the monitor have? "))
credits_per_step = input("Is one monitor step equal to one credit used? ")
daily_credit_budget = float(input("What is your daily credit budget? "))


minutes_per_day = 1440
runs_per_day = int((minutes_per_day / runs_in_minutes))
total_daily_runs = (runs_per_day * job_run_locations) * locations
daily_credits = (total_daily_runs * monitor_steps)

if credits_per_step == "no" or credits_per_step == "No" or credits_per_step == "NO":
    credit_step_cost = float(input("What is the credit cost per monitor step? "))
    daily_credits = (daily_credits * credit_step_cost)

weekly_credits = (daily_credits * 7)
monthly_credits = (daily_credits * 30)
yearly_credits = (daily_credits * 365)

print("\nMONITOR SUMMARY")
print("---------------")
print(f"Monitor Name: {monitor_name}")
print(f"Monitor Runs Per Day: {total_daily_runs}")
print(f"Credits Used Daily: {daily_credits}")
print(f"Credits Used Weekly: {weekly_credits}")
print(f"Credits Used Monthly: {monthly_credits}")
print(f"Credits Used Yearly: {yearly_credits}")


if daily_credits > daily_credit_budget:
    print(f"WARNING: Your daily credit consumption exceeds the budget threshold of {daily_credit_budget:.2f}")