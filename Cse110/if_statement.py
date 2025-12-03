temperature = float(input("What is your temperature in degrees Celsius? "))
if temperature > 40.5:
    print("Go to the hospital!")
elif temperature > 37.5: # colon is necessary for if statements
    print("Call your doctor.")
else:
    print("Consider rest or medicine.")

print("Have a nice day!")