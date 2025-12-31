active = True

while active:
    age = input("\nif you want to quit, enter 0\nHow old are you? ")
    age = int(age)
    if age == 0:
        active = False
    elif 0 < age < 3:
        print("your ticket price is 3$")
    elif 3 <= age <12:
        print("your ticket price is 10$")
    else:
        print("your ticket price is 15$")
    