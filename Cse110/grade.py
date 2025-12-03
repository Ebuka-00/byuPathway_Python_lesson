# ask the user for the grade 
grade = float(input("What is the grade percent? "))
#figure out the letter grade 
if grade >= 90:
    letter = "A"
elif grade >= 80:
    letter = "B"
elif grade >= 70:
    letter = "C"
elif grade >= 60:
    letter = "D"
else:
    letter = "F"


#display the letter grade
if grade >= 70:
    print("Congratulations! You have passed the course!")
else:
    print("Sorry, please try the course again.")

# get the last_digit
last_digit = grade % 10
sign = "" 
# determine the  sign 
if last_digit >= 7:
    sign = "+"
elif last_digit < 3:
    sign = "-"
else:
    sign = ""
# handle expressions (A+, F+, F-)
if letter == "A" and sign == "+":
    sign = ""
elif letter == "F":
    sign = ""

print(f"You have earned the grade {letter}{sign}.")