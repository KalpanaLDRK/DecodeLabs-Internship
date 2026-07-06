"""
Smart Student Assistant Chatbot

This is a console-based rule-based AI chatbot for DecodeLabs Project 1.
It uses dictionaries to store predefined questions and responses.

The chatbot does not use machine learning or external libraries.
"""


FALLBACK_MESSAGE = (
    "\nSmart Student Assistant: Sorry, I don't understand that question.\n"
    "Please ask one of the available questions."
)


TOPICS = {
    "1": {
        "title": "University Student Assistant",
        "welcome": "Welcome to the University Student Assistant section.",
        "responses": {
            "study tips": "Study for 25-30 minutes at a time, take short breaks, and revise regularly to improve memory.",
            "assignment": "Start your assignment early, divide it into smaller tasks, and proofread it before submission.",
            "exam": "Prepare a study schedule, practice past papers, and review important concepts before the exam.",
            "attendance": "Regular attendance helps you understand lessons better and improves your academic performance.",
            "presentation": "Keep your slides simple, practice speaking confidently, and maintain eye contact with your audience.",
            "group work": "Communicate clearly, share responsibilities equally, and respect everyone's ideas.",
            "time management": "Plan your day, prioritize important tasks, and avoid procrastination.",
            "library": "Use the library to access books, research materials, and quiet study spaces.",
            "internship": "Internships provide practical experience, improve technical skills, and help build your professional network.",
            "timetable": "Create a weekly timetable that balances study time, assignments, and relaxation.",
        },
    },
    "2": {
        "title": "Computer Engineering",
        "welcome": "Welcome to the Computer Engineering section.",
        "responses": {
            "python": "Python is beginner-friendly and widely used in AI, automation, web development, and data science.",
            "java": "Java is widely used for enterprise software, Android development, and object-oriented programming.",
            "c programming": "C is a powerful programming language that helps you understand memory management and programming fundamentals.",
            "database": "A database stores, organizes, and retrieves data efficiently using systems like MySQL or PostgreSQL.",
            "networking": "Networking allows computers to communicate and share resources through wired or wireless connections.",
            "git": "Git is a version control system that tracks changes in your code and supports team collaboration.",
            "github": "GitHub is an online platform where developers store, share, and collaborate on Git projects.",
            "operating system": "An operating system manages hardware resources and provides services for software applications.",
            "machine learning": "Machine learning enables computers to learn patterns from data and make predictions without explicit programming.",
            "ai": "Artificial Intelligence enables computers to perform tasks such as learning, reasoning, and problem-solving.",
        },
    },
    "3": {
        "title": "Electrical Engineering",
        "welcome": "Welcome to the Electrical Engineering section.",
        "responses": {
            "voltage": "Voltage is the electrical force that pushes electric current through a circuit.",
            "current": "Current is the flow of electric charge and is measured in amperes (A).",
            "resistance": "Resistance limits the flow of current and is measured in ohms.",
            "capacitor": "A capacitor stores electrical energy temporarily and releases it when needed.",
            "transformer": "A transformer increases or decreases AC voltage using electromagnetic induction.",
            "motor": "An electric motor converts electrical energy into mechanical motion.",
            "generator": "A generator converts mechanical energy into electrical energy.",
            "power": "Electrical power is the rate at which electrical energy is used or produced, measured in watts.",
            "ohms law": "Ohm's Law states that Voltage equals Current multiplied by Resistance (V = I x R).",
            "safety": "Always switch off the power supply and use protective equipment before working with electrical circuits.",
        },
    },
    "4": {
        "title": "Student Health & Relaxation",
        "welcome": "Welcome to the Student Health & Relaxation section.",
        "responses": {
            "stress": "Manage stress by taking regular breaks, exercising, and maintaining a healthy routine.",
            "anxiety": "Practice deep breathing, stay organized, and seek support if anxiety becomes overwhelming.",
            "sleep": "Aim for 7-9 hours of quality sleep each night to improve concentration and learning.",
            "water": "Drink enough water daily to stay hydrated and maintain your energy levels.",
            "exercise": "Regular exercise improves physical health, reduces stress, and boosts concentration.",
            "meditation": "Meditation helps calm the mind, improve focus, and reduce stress.",
            "breathing": "Slow, deep breathing helps your body relax and reduces anxiety.",
            "healthy food": "Eat balanced meals with fruits, vegetables, proteins, and whole grains to stay healthy.",
            "headache": "Rest, drink water, and avoid excessive screen time if you have a mild headache.",
            "break": "Take a 5-10 minute break after every study session to improve focus and productivity.",
        },
    },
    "5": {
        "title": "Study Motivation",
        "welcome": "Welcome to the Study Motivation section.",
        "responses": {
            "motivation": "Stay motivated by setting clear goals and celebrating small achievements.",
            "focus": "Study in a quiet place and remove distractions such as unnecessary phone notifications.",
            "confidence": "Build confidence by practicing regularly and believing in your ability to improve.",
            "discipline": "Discipline means following your study plan consistently, even when motivation is low.",
            "goals": "Set realistic short-term and long-term goals to stay focused on your progress.",
            "failure": "Failure is part of learning. Analyze your mistakes and use them to improve.",
            "success": "Success comes from consistent effort, patience, and continuous learning.",
            "procrastination": "Start with a small task to overcome procrastination and build momentum.",
            "habits": "Good daily habits lead to better academic performance and personal growth.",
            "productivity": "Prioritize important tasks and follow a daily plan to increase productivity.",
        },
    },
    "6": {
        "title": "AI Learning Assistant",
        "welcome": "Welcome to the AI Learning Assistant section.",
        "responses": {
            "ai": "Artificial Intelligence enables machines to perform tasks that normally require human intelligence.",
            "machine learning": "Machine Learning is a branch of AI where computers learn patterns from data to make predictions.",
            "deep learning": "Deep Learning uses multiple layers of neural networks to solve complex problems like image and speech recognition.",
            "chatbot": "A chatbot is a program that communicates with users through text or voice conversations.",
            "computer vision": "Computer Vision enables computers to recognize and understand images and videos.",
            "nlp": "Natural Language Processing (NLP) allows computers to understand and generate human language.",
            "neural network": "A neural network is a computational model inspired by the human brain that learns from data.",
            "robotics": "Robotics combines engineering and AI to build intelligent machines that perform tasks automatically.",
            "automation": "Automation uses technology to perform repetitive tasks efficiently with minimal human intervention.",
            "data science": "Data Science involves collecting, analyzing, and interpreting data to support better decision-making.",
        },
    },
}


def show_welcome():
    """Display the welcome message."""
    print("=" * 50)
    print("      SMART STUDENT ASSISTANT CHATBOT")
    print("=" * 50)
    print("Welcome! I am here to help students with useful topics.")
    print("Type 'exit' anytime to close the chatbot.")


def show_main_menu():
    """Display the main menu."""
    print("\nSelect a Topic\n")

    for menu_number, topic in TOPICS.items():
        print(f"{menu_number}. {topic['title']}")

    print("7. Exit")


def show_common_commands():
    """Display the commands available inside every topic."""
    print("\nCommands:")
    print("back - Return to the Main Menu")
    print("exit - Exit the chatbot completely")


def exit_message():
    """Display the final goodbye message."""
    print("\nThank you for using Smart Student Assistant Chatbot.")
    print("Goodbye!")


def show_available_questions(responses):
    """Display available questions for the selected topic."""
    print("\nAvailable Questions:")

    for question in responses:
        print(question)

    show_common_commands()


def run_topic(topic):
    """Run one chatbot topic using its dictionary of responses."""
    title = topic["title"]
    welcome = topic["welcome"]
    responses = topic["responses"]

    print(f"\n--- {title} ---")
    print(f"Smart Student Assistant: {welcome}")
    show_available_questions(responses)

    while True:
        user_input = input("\nStudent: ").lower().strip()

        if user_input == "back":
            print("\nSmart Student Assistant: Returning to Main Menu...")
            return "back"

        if user_input == "exit":
            exit_message()
            return "exit"

        answer = responses.get(user_input, FALLBACK_MESSAGE)

        if answer == FALLBACK_MESSAGE:
            print(answer)
            show_available_questions(responses)
        else:
            print(f"Smart Student Assistant: {answer}")
            show_available_questions(responses)


def main():
    """Control the complete chatbot program."""
    show_welcome()

    while True:
        show_main_menu()
        choice = input("\nEnter your choice (1-7): ").lower().strip()

        if choice in TOPICS:
            result = run_topic(TOPICS[choice])

            if result == "exit":
                break
        elif choice == "7" or choice == "exit":
            exit_message()
            break
        else:
            print("\nSmart Student Assistant: Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
