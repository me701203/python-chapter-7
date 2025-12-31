prompt = "\nwhat toppings do you want on your pizza? "

active = True
while active:
    toppings = input(prompt)
    if toppings == 'quit':
        break
    else:
        print(f"we will add {toppings} to your pizza")

print("we will make your pizza ready soon")