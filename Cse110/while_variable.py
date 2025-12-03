# before using a varible in while you need to define it before the loop 
payment = float(input("What is the payment amount? "))

penalty = 0.0

while payment < 0:
    print("sorry payment must be non-negative")

    penalty = 5.0

    payment = float(input("What is the payment amount? "))