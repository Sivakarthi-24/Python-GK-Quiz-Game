from api import fetch_questions, convert_questions

api_questions = fetch_questions(5, "easy")

if api_questions:
    questions = convert_questions(api_questions)

    for question in questions:
        print(question)