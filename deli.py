sandwich_orders = ['kalbas', 'pastrami', 'bandari', 'macaroni', 'pastrami', 'hot dog', 'felafel', 'kuku sabzi', 'kuku sibzamini', 'pastrami']
finished_sandwiches = []

print(" the deli has run out of pastrami")
while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')

print(f"here is all the sandwiches left: {sandwich_orders}")

while sandwich_orders:
    sandwich = sandwich_orders.pop()
    finished_sandwiches.append(sandwich)
    print(f"I made your {sandwich.title()} sandwich")

print(f"Today we made these sandwiches:\n{finished_sandwiches}")

#dream vacation

polls = {}

polling_active = True
while polling_active:
    name = input("Hi, Enter your name: ")
    dream_place = input("where would you like to have a vacation? ")
    
    polls[name] = dream_place

    get_out = input("do you want to continue adding names and places? y/n ")
    if get_out == 'n':
        polling_active = False

print("------ poll results------\n")
for name, dream_place in polls.items():
    print(f"{name.title()} would love to go to {dream_place.title()} for a vacation")