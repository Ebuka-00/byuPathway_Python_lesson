print("Please enter the following information:")
print() #blank line for spacing

first_name = input("First Name: ")
last_name = input("Last Name: ")
email_address = input("Email Address: ")
phone_number = input("Phone Number: ")
job_title = input("Job Title: ")
id_number = input("ID Number: ")

print(f"\nThe ID Card Information:")
print("-----------------------------------")
print(f"{last_name.upper()},{first_name.capitalize()}")
print(f"{job_title.title()}")
print(f"{id_number}")
print()
print(f"{email_address.lower()}")
print(f"{phone_number}")

print("-------------------------------")

