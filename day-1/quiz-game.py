import random

#  Store questions and answers in a list of dictionaries.
# Use a loop to ask each question.
# Keep score and display at the end.
#
# Extension:
#
# - Add categories to each question, e.g., "math", "geography", "programming".
# - Allow the user to choose a category before starting the quiz.
# - Add a timer for each question (e.g., 10 seconds). If the user doesn’t answer in time, mark it wrong.
# - Keep track of score per category and display it at the end.
# - Optionally, shuffle the questions so the order changes each time.

welcome_message = "Welcome to the Python quiz game! It's 5 questions all about Python!"
print(welcome_message)

quiz = [
    {"question": "This programming language was named after which famous the British comedy group?", "answer": "Monty Python", "feedback": "Python is not named after the snake. It was actually named after the British comedy group Monty Python (the creator was a fan)."},
    {"question": "Which programming language is older? Python or Java? ", "answer": "Python", "feedback": "Python was first released in 1991, while Java was released in 1995"},
    {"question": "True or False? Python is open-source.", "answer": "True", "feedback": "True. Meaning its source code is freely available for anyone to inspect, modify and distribute."},
    {"question": "Also known as PSF, this organisation oversees the development of Python. What the organisation's full name?", "answer": "Python Software Foundation",
     "feedback": " The Python Software Foundation (PSF) manages the language and allows for a wide community of developers to contribute to its growth."},
    {"question": "How do you separate code into blocks in Python?", "answer": "Indentation",
     "feedback": "Python uses indentation to separate code into blocks, making it unique among other programming languages."}
]

# Shuffles question order
random.shuffle(quiz)

score = 0
question_number = 1

for q in quiz:
    user_answer = input("Question " + str(question_number) + ": " + q["question"] + " ")
    if user_answer.lower() == q["answer"].lower():
        print("Correct!")
        score += 1
    else:
        print("Wrong!")
        print("Feedback:", q["feedback"])

    question_number += 1

print("Quiz over! Here's Your score:", score, "/", len(quiz))