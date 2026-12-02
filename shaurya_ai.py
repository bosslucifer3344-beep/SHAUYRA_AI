
import datetime
import random
import webbrowser
import os

print("=" * 40)
print("       WELCOME TO SHAURYA AI")
print("=" * 40)

name = input("What is your name? ")

print(f"\nHello {name}! I am Shaurya AI.")
print("Type 'help' to see what I can do.")
print("Type 'exit' to close AI.\n")

while True:

    command = input("You: ").lower().strip()

    if command == "hello" or command == "hi":
        print("SHAURYA AI: Hello! How can I help you?")

    elif command == "time":
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        print("SHAURYA AI: Current time is", current_time)

    elif command == "date":
        today = datetime.date.today()
        print("SHAURYA AI: Today's date is", today)

    elif command == "joke":
        jokes = [
            "Why was the computer cold? It left its Windows open!",
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why did the Python programmer wear glasses? To improve their C#!"
        ]
        print("SHAURYA AI:", random.choice(jokes))

    elif command == "google":
        webbrowser.open("https://www.google.com")
        print("SHAURYA AI: Opening Google.")

    elif command == "youtube":
        webbrowser.open("https://www.youtube.com")
        print("SHAURYA AI: Opening YouTube.")

    elif command == "calculator":
        os.system("calc")
        print("SHAURYA AI: Opening calculator.")

    elif command == "help":
        print("""
Available commands:

hello       - Greet AI
time        - Show current time
date        - Show today's date
joke        - Tell a joke
google      - Open Google
youtube     - Open YouTube
calculator  - Open calculator
help        - Show commands
exit        - Close AI
""")

    elif command == "exit":
        print("SHAURYA AI: Goodbye!")
        break

    else:
        print("SHAURYA AI: Sorry, I don't understand that command.")
