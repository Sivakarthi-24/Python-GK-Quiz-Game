
import random

play_again = "y"

while play_again == "y":

    file = open("questions.txt", "r")

    score = 0
    wrong_answers = []
    questions = []

    for line in file:
        question, answer = line.strip().split("|")
        questions.append((question, answer))

    file.close()

    random.shuffle(questions)

    for question, answer in questions:

        user_answer = input(question + " ")

        if user_answer.strip().lower() == answer.strip().lower():
            print("Correct answer!")
            score = score + 1
        else:
            print("Wrong answer!")
            print("Correct answer:", answer)
            wrong_answers.append((question, answer))

        print()

    total = len(questions)
    percentage = (score / total) * 100

    print("\n========== QUIZ RESULT ==========")
    print("Final score:", score, "/", total)
    print("Percentage:", round(percentage, 2), "%")

    print("\n========== WRONG QUESTIONS ==========")

    if len(wrong_answers) == 0:
        print("Excellent! All answers are correct.")
    else:
        for question, answer in wrong_answers:
            print("Question:", question)
            print("Correct answer:", answer)
            print()

    play_again = input("Play again? (y/n): ").strip().lower()
    while play_again!= "y" or "n":
        play_again = input("Play again? (y/n): ").strip().lower()
        

print("Thank you for playing!")
