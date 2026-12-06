import html
import random
import requests

def convert_questions(api_questions):

    converted_questions = []

    letters = ["A", "B", "C", "D"]

    for question in api_questions:

        question_text = html.unescape(question["question"])

        correct_answer = html.unescape(question["correct_answer"])

        incorrect_answers = [
            html.unescape(answer)
            for answer in question["incorrect_answers"]
        ]

        choices = incorrect_answers + [correct_answer]

        random.shuffle(choices)

        position = choices.index(correct_answer)

        answer = letters[position]

        formatted_choices = []

        for i in range(4):
            formatted_choices.append(letters[i] + "." + choices[i])

        new_question = {
            "text": question_text,
            "choices": formatted_choices,
            "answer": answer
        }

        converted_questions.append(new_question)

    return converted_questions
def fetch_questions(amount, difficulty=None):

    url = "https://opentdb.com/api.php"

    params = {
        "amount": amount,
        "type": "multiple"
    }

    if difficulty:
        params["difficulty"] = difficulty

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        if not isinstance(data, dict):
            print("Invalid API response.")
            return None

        if data.get("response_code") != 0:
            print("Unable to fetch questions. API error:", data.get("response_code"))
            return None

        results = data.get("results")

        if not isinstance(results, list) or not results:
            print("No valid questions received.")
            return None

        return results

    except requests.Timeout:
        print("The Trivia API took too long to respond.")

    except requests.RequestException:
        print("Unable to connect to the Trivia API.")

    except ValueError:
        print("The API returned invalid JSON.")

    return None
