# Smart Student Assistant Chatbot

Smart Student Assistant Chatbot is a beginner-friendly console application written in Python. It helps students by answering common questions about university life, computer engineering, electrical engineering, health, motivation, and artificial intelligence.

## Project Overview

This project is a rule-based chatbot. The program displays a main menu, lets the user select a topic, and responds to predefined student questions stored in dictionaries. It is designed using basic Python concepts such as:

- Functions
- `if`, `elif`, and `else` statements
- `while` loops
- Dictionaries
- String input and output
- Menu-based program control

## Features

- Simple console-based chatbot interface
- Six main topic areas
- Dictionary-based predefined responses
- Reusable topic function to reduce repeated code
- Topic-specific question lists
- `back` command to return to the main menu
- `exit` or menu option `7` to close the chatbot
- Beginner-friendly structure with reusable functions

## Topic Areas

1. University Student Assistant
2. Computer Engineering
3. Electrical Engineering
4. Student Health and Relaxation
5. Study Motivation
6. AI Learning Assistant

## File Structure

```text
Task-1-KalpanaLiyanage/
├── smart_student_assistant.py
├── README.md
├── requirements.txt
├── data/
│   ├── chatbot_topics.csv
│   └── sample_questions.csv
└── sample_conversation.txt
```

## Requirements

This project uses only the Python standard library. No external packages are required.

Recommended Python version:

```text
Python 3.8 or higher
```

## How to Run

Open a terminal or command prompt in the project folder and run:

```bash
python smart_student_assistant.py
```

If your system uses `python3`, run:

```bash
python3 smart_student_assistant.py
```

## Example Usage

```text
Enter your choice (1-7): 2
Student: python
Smart Student Assistant: Python is beginner-friendly and widely used in AI, automation, web development, and data science.
Student: back
Smart Student Assistant: Returning to Main Menu...
```

## Notes

The current version is rule-based, so it only understands the exact questions shown in each topic menu. It uses `responses.get(user_input, fallback_message)` to select answers from dictionaries.

This project is not a machine learning chatbot. It remains a simple rule-based AI chatbot for DecodeLabs Project 1.

If characters such as dashes or symbols display incorrectly, save the Python file using UTF-8 encoding.

## Author

Kalpana Liyanage
