# clients = ["John","Mary"]
# print(clients)

# a method is a function that be use directly in a variable 
# append is a list method 
# append is use to add items in list 
# variable.append()
# example with for loop and input 
clients = []

clients.append("Peter")
clients.append("Philp")

new_client = input("Add a new client")
clients.append(new_client)

for client in clients:
    print(client)