#Quick Exercise
favourite_food = "nachos"
birth_year = 1993
print(f"I was born in {birth_year} and my favourite food is {favourite_food}.")

#Challenge 1: Mixed Casting
#Use input() to grab a number value from the user and cast it to a float.
#Divide the new float by any number and cast the result to an int.
#Use input() to grab the name of a user and print "Hello [name]!".

user_number = float(input("Enter a number: "))
print("Your float number is", user_number)
int_result = int(user_number / 2)
print("Your number divided by 2 is", int_result)

user_name = input("What is your name? ")
print(f"Hello {user_name}!")

#Challenge 2: Rectangle Area
#Grab a number value height from the user and store it as an int.
#Grab a number value width from the user and store it as an int.
#Print the area of a rectangle using the provided height and width.
height = int(input("Enter the rectangle's height: "))
width = int(input("Enter the rectangle's width: "))
area = height * width
print("The retangle area is", area)