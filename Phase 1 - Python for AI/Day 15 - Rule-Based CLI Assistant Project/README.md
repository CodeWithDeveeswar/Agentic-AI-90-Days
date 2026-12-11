# PyBuddy CLI Assistant

A simple rule-based CLI assistant built using Python.

## Features

- Greeting and help commands
- Display current time, date, and day
- Random jokes and motivational quotes
- Add and multiply numbers
- Calculate square and check even or odd numbers
- Roll a dice and flip a coin
- Generate passwords
- Count words and reverse text
- Add, list, and complete TODO tasks
- Clear the terminal screen
- Exit the assistant

## Requirements

- Python 3.14.x
- Built-in Python modules:
  - random
  - secrets
  - string
  - os
  - datetime

## Run the Project

```bash
python PyBuddy_CLI_Assistant.py
```

## Available Commands

| Command                 | Description                               |
| ----------------------- | ----------------------------------------- |
| `hello`                 | Greet PyBuddy                             |
| `help`                  | Show available commands                   |
| `name`                  | Display assistant name                    |
| `time`                  | Show current time                         |
| `date`                  | Show current date                         |
| `day`                   | Show current day                          |
| `joke`                  | Display a random joke                     |
| `quote`                 | Display a random quote                    |
| `motivate`              | Display a motivational quote              |
| `add 10 20`             | Add two numbers                           |
| `multiply 10 20`        | Multiply two numbers                      |
| `square 6`              | Calculate square                          |
| `even 8`                | Check even or odd                         |
| `roll`                  | Roll a dice                               |
| `flip`                  | Flip a coin                               |
| `password`              | Generate a password                       |
| `password 16`           | Generate a password with specified length |
| `count hello world`     | Count words                               |
| `reverse python`        | Reverse text                              |
| `todo add Learn Python` | Add a task                                |
| `todo list`             | Display tasks                             |
| `todo done 1`           | Complete a task                           |
| `clear`                 | Clear terminal screen                     |
| `bye`                   | Exit PyBuddy                              |
