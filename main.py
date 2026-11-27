import csv
from chatbot import ChatBot

# Create chatbot object
bot = ChatBot()

# Student CSV summary
def student_summary():

    with open("students.csv", "r") as file:
        students = csv.DictReader(file)

        total = 0
        marks = 0

        print("\n----- STUDENT SUMMARY -----")

        for student in students:
            print(
                student["name"],
                "-",
                student["department"],
                "-",
                student["marks"]
            )

            total += 1
            marks += int(student["marks"])

        if total > 0:
            print("\nTotal Students:", total)
            print("Average Marks:", marks / total)


# Chatbot interaction
print(f"\nWelcome to {bot.name}!")

while True:

    message = input("\nYou: ")

    if message.lower() == "exit":
        print("Chat ended!")
        break

    bot.add_message(message)

    reply = bot.get_reply(message)

    print(f"{bot.name}: {reply}")

    if message.lower() == "students":
        student_summary()