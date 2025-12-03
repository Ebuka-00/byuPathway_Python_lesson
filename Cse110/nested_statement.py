temperature = float(input("What is your temperature outside ? "))

if temperature < -15:
    print(" it is too cold. Don't go!")
elif temperature < 5:
    weather = input("What is the weather like (snow, rain, sunny)? ")
    if weather == "snow":
        print("Better stay inside")
    elif weather == "rain":
        print("Go ahead and run, but bring a rain gear")
    elif weather == "sunny":
        print(" Dress warmly and go for a walk!")
    else:
        print("Unknown weather type!")
