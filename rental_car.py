message = input("what brand of car do you want? ")
print(f"let me check if I can find {message}\n")

#Restaurant Seating
number_of_people = input("how many people are going to eat here? ")
number_of_people = int(number_of_people)
if number_of_people >= 8:
    print("you need to wait\n")
else:
    print("let me show you your table\n")

#mutiple of 10
number = input("enter a number and let's see if it's a multiple of 10: ")
number = int(number)
if number % 10 == 0:
    print(f"{number} is a multiple of 10")
else:
    print(f"{number} is Not a multiple of 10")