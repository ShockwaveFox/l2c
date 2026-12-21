# Project 1 - Personal Fitness Calculator - write a program that takes info about a workout and exercises, prints a summary and total reps and weight
exercise = input("What exercise did you do? ")
previous_weight = float(input("How much weight did you lift last workout in kg? "))
weight = float(input("How much weight did you lift in kg? "))
reps = int(input("How many repetitions did you do? "))
sets = int(input("How many sets did you do? "))

print(f"\nExercise: {exercise}")
print(f"Previous weight: {previous_weight} kg")
print(f"Weight (KG): {weight} kg")
print(f"Repetitions: {reps}")
print(f"Sets: {sets}")

print("\nWeight Lifted Progress:")
if weight > previous_weight:
    print("Congratulations, you lifted more weight than last time!")

if weight < previous_weight:
    print("You lifted less than last time, keep trying!")

if weight == previous_weight:
    print("You lifted the same as last time!")

total_reps = reps * sets
total_weight = total_reps * weight
one_rep_max = weight * (1 + reps / 30)

print("\nWorkout Summary")
print(f"Exercise: {exercise}")
print(f"Total Repetitions: {total_reps}")
print(f"Total weight lifted: {total_weight} kg")
print(f"Estimated 1 rep max: {one_rep_max:.2f} kg")