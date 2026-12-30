print("Welcome to NOVA!")
print("Your personal developer assistant.")
print("=" * 30)
print("       NOVA ASSISTANT")
print("=" * 30)
print("Let's create your profile!\n")

name = "Aryaman"
age = 20
daily_hours = 3.5
is_beginner = True

hours = 3
hours = hours + 2
print(hours)
daily_study_hours = 3     # Good
dsh = 3                   # Unclear
dailyStudyHours = 3       # Not conventional Python
daily_hours = 3.5

weekly_hours = daily_hours * 7
yearly_hours = daily_hours * 365

name = input("Enter your name: ")
print("Welcome,", name)
age = int(input("Enter your age: "))
hours = float(input("Daily study hours: "))

name = "Aryaman"
age = 20

print(f"Welcome, {name}!")
print(f"You are {age} years old.")
print(f"Next year, you will be {age + 1}.")
hours = 3.56789

print(f"{hours:.1f}")
print(f"{hours:.2f}")

print(f"{'Name':<15} {'Aryaman'}")
print(f"{'Language':<15} {'Python'}")
print(f"{'Daily hours':<15} {3.5:.1f}")