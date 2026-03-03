# Functions exercises

# 1. My first function
# Write a function called my_first_function. Your function should take in a string as an argument. It should print in the format: "I love {argument}!".

def my_first_function(argument):
    message = f"I love {argument}!"
    return message
print(my_first_function("Rock & Roll!"))
print(my_first_function("juice"))

#2. Tripler
# Write a function tripler(). It should take in a number and return the number × 3. Print the results with three different arguments.

def tripler(num):
    return num * 3

print(tripler(5))
print(tripler(77))
print(tripler(99.9))

# 3. Greeter function
# Write a function greet() that takes a name as a parameter. It should return "Hello, {name}!".

def greet(name):
    return f"Hello, {name}!"

print(greet("Bernadine"))

# 4. Even or Odd?
# Write a function is_even() that takes a number as input. Return "Even" if the number is even, "Odd" if it’s odd.

def is_even(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(is_even(5))
print(is_even(500))