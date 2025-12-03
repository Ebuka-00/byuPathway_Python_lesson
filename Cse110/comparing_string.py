animal = input("What is your favorite animal? ")
animal = animal.lower()

sound = ""
if animal == "cat":
    sound = "Meow!"
elif animal == "dog":
    sound = "Woof!"
else:
    print(f"The {animal} makes the sound: {sound}.")