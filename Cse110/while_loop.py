# while loop can be used to repeat a block of code as long as a certain condition is true.

payment = float(input("What is the payment amount? "))

while payment < 0:
    print("sorry payment must be non-negative")

    payment = float(input("What is the payment amount? "))
    
print(f"Your payment amount is ${payment:.2f}")