grade = int(input("Enter your grade: "))

if grade >= 80:
    letter = "B"
elif grade >= 90:
    letter = "A"


print(f"You have earned the grade {letter}.")