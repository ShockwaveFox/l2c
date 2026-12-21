# 1 rep max calculator
exercise = input("What exercise did you do? ")
weight = float(input("How much weight did you lift in kg? "))
reps = int(input("How many repetitions did you do? "))
one_rep_max = weight * (1 + reps / 30)
seventy = one_rep_max * 0.7
eighty = one_rep_max * 0.8
ninety = one_rep_max * 0.9

print(f"\nExercise: {exercise}")
print(f"Estimated 1 rep max: {one_rep_max:.2f}kg")
print(f"70% of 1 rep max: {seventy:.2f}kg")
print(f"80% of 1 rep max: {eighty:.2f}kg")
print(f"90% of 1 rep max: {ninety:.2f}kg")