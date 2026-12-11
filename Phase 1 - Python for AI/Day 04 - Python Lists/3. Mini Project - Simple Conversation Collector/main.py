# Day 4 - Python Lists

# Mini Project - Simple Conversation Collector

# Build a tiny program that collects three questions from the user and stores them in a list.

questions = []

q1 = input("Enter question 1: ")
q2 = input("Enter question 2: ")
q3 = input("Enter question 3: ")

questions.append(q1)
questions.append(q2)
questions.append(q3)

print("Your questions:")
for number, question in enumerate(questions, start=1):
    print(f"Question {number}: {question}")