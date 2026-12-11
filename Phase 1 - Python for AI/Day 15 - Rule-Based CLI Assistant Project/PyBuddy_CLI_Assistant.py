# Day 15 - Rule-Based CLI Assistant Project

# PyBuddy CLI Assistant

import random
import secrets
import string
import os
from datetime import datetime


tasks = []

jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the Python developer wear glasses? To improve C#!",
    "A SQL query walks into a bar and asks: Can I join you?"
]

quotes = [
    "Great things take time. Keep learning!",
    "Small progress is still progress.",
    "Don't stop when you're tired. Stop when you're done."
]


def get_response(message):
    message = message.strip()

    if not message:
        return "Please enter a command. Type 'help' to see commands."

    parts = message.split()
    command = parts[0].lower()
    args = parts[1:]

    if command in ["hello", "hi", "hey"]:
        return "Hello! Welcome to PyBuddy."

    elif command == "help":
        return (
            "Commands:\n"
            "hello, help, name, time, date, day,\n"
            "joke, quote, motivate, add, multiply,\n"
            "square, even, roll, flip, password,\n"
            "count, reverse, todo add, todo list,\n"
            "todo done, clear, bye"
        )

    elif command == "name":
        return "I'm PyBuddy, your Python assistant!"

    elif command == "time":
        return datetime.now().strftime("Current time: %I:%M %p")

    elif command == "date":
        return datetime.now().strftime("Today's date: %d-%m-%Y")

    elif command == "day":
        return datetime.now().strftime("Today is %A")

    elif command == "joke":
        return random.choice(jokes)

    elif command in ["quote", "motivate"]:
        return random.choice(quotes)

    elif command in ["add", "multiply"]:
        try:
            if len(args) != 2:
                return f"Usage: {command} 10 20"

            a, b = map(float, args)

            if command == "add":
                return f"Result: {a + b:g}"

            return f"Result: {a * b:g}"

        except ValueError:
            return "Please enter two valid numbers."

    elif command == "square":
        try:
            if len(args) != 1:
                return "Usage: square 6"

            number = float(args[0])
            return f"Square: {number ** 2:g}"

        except ValueError:
            return "Please enter a valid number."

    elif command == "even":
        try:
            if len(args) != 1:
                return "Usage: even 8"

            number = int(args[0])
            return (
                f"{number} is even."
                if number % 2 == 0
                else f"{number} is odd."
            )

        except ValueError:
            return "Please enter a valid integer."

    elif command == "roll":
        return f"You rolled a {random.randint(1, 6)}!"

    elif command == "flip":
        return random.choice(["Heads", "Tails"])

    elif command == "password":
        length = 12

        if args:
            try:
                length = int(args[0])
                if not 8 <= length <= 64:
                    return "Password length must be between 8 and 64."
            except ValueError:
                return "Usage: password or password 16"

        characters = string.ascii_letters + string.digits + "!@#$%"
        password = "".join(
            secrets.choice(characters) for _ in range(length)
        )
        return f"Generated password: {password}"

    elif command == "count":
        text = " ".join(args)
        if not text:
            return "Usage: count hello world"
        return f"Word count: {len(text.split())}"

    elif command == "reverse":
        text = " ".join(args)
        if not text:
            return "Usage: reverse python"
        return f"Reversed: {text[::-1]}"

    elif command == "todo":
        if not args:
            return "Usage: todo add <task> | todo list | todo done <number>"

        action = args[0].lower()

        if action == "add":
            task_name = " ".join(args[1:]).strip()
            if not task_name:
                return "Please provide a task name."

            tasks.append({"name": task_name, "done": False})
            return f"Task added: {task_name}"

        elif action == "list":
            if not tasks:
                return "Your task list is empty."

            return "\n".join(
                f"{i}. [{'x' if task['done'] else ' '}] {task['name']}"
                for i, task in enumerate(tasks, start=1)
            )

        elif action == "done":
            try:
                index = int(args[1]) - 1

                if not 0 <= index < len(tasks):
                    return "Task number not found."

                tasks[index]["done"] = True
                return f"Completed: {tasks[index]['name']}"

            except (ValueError, IndexError):
                return "Usage: todo done 1"

        return "Unknown todo action. Try: todo add, todo list, todo done."

    elif command == "clear":
        os.system("cls" if os.name == "nt" else "clear")
        return "Screen cleared! How can I help?"

    elif command in ["bye", "exit", "quit"]:
        return "Goodbye! Keep learning Python."

    return "Unknown command. Type 'help' to see available commands."


def main():
    print("=" * 40)
    print("  Welcome to PyBuddy CLI Assistant")
    print("  Type 'help' to see commands")
    print("  Type 'bye' to exit")
    print("=" * 40)

    while True:
        message = input("\nYou: ")
        response = get_response(message)
        print(f"PyBuddy: {response}")

        if message.strip().lower() in ["bye", "exit", "quit"]:
            break


if __name__ == "__main__":
    main()