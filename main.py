
import random
import json
import time

with open("decks.json", "r") as file:
    data = json.load(file)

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
