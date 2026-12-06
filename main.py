import random
import json
import time
from api import fetch_questions, convert_questions

with open("decks.json", "r") as file:
    data = json.load(file)

print("1. Local Quiz")
print("2. Online Quiz")

choice = input("Choose your quiz: ")

if choice == "2":

    api_questions = fetch_questions(5)

    if api_questions:
        questions = convert_questions(api_questions)

    else:
        print("Online quiz unavailable.")
        print("Switching to local quiz...")
        questions = data["decks"][0]["questions"]

else:
    questions = data["decks"][0]["questions"]

score = 0

random.shuffle(questions)

for question in questions:
    print(question["text"])

    for choice in question["choices"]:
        print(choice)

    start_time = time.time()

    user_answer = input("Your answer (A/B/C/D): ").strip().upper()

    elapsed_time = time.time() - start_time

    if elapsed_time > 15:
        print("Time's up!")
        print("Correct answer:", question["answer"])

    elif user_answer not in ["A", "B", "C", "D"]:
        print("Invalid answer!")
        print("Correct answer:", question["answer"])

    elif user_answer == question["answer"].upper():
        print("Correct!")
        score = score + 1

    else:
        print("Wrong!")
        print("Correct answer:", question["answer"])

    print()

print("Quiz completed!")

percentage = (score / len(questions)) * 100

print("Your score:", score, "/", len(questions))
print("Percentage:", round(percentage, 2), "%")
