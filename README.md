
# QuizCraft – Flashcard & Quiz Trainer

QuizCraft is a Python-based quiz application developed as part of my SkillMe Python Internship. It allows users to test their general knowledge through local quizzes and online multiple-choice quizzes.

## Features

- **Local Quiz:** Play quizzes using questions stored in `decks.json`.
- **Online Quiz:** Fetch multiple-choice questions from the Open Trivia Database API.
- **Randomized Questions:** Questions and answer choices are shuffled.
- **Time Limit:** Answer each question within 15 seconds.
- **Score Tracking:** Displays the final score and percentage.
- **JSON Storage:** Stores quiz questions and decks in JSON format.
- **HTML Entity Decoding:** Displays API questions without HTML encoding.
- **Error Handling:** Handles network errors, API errors, and invalid responses.
- **Offline Support:** Automatically switches to the local quiz when the online API is unavailable.

## Technologies Used

- Python
- JSON
- Requests Library
- REST API
- Open Trivia Database API

## Project Structure

```text
Python-GK-Quiz-Game/
│
├── main.py
├── api.py
├── test_api.py
├── decks.json
└── README.md
```

## Installation

1. Clone this repository:

```bash
git clone https://github.com/Sivakarthi-24/Python-GK-Quiz-Game.git
```

2. Navigate to the project folder:

```bash
cd Python-GK-Quiz-Game
```

3. Install the required library:

```bash
python -m pip install requests
```

## How to Run

Run the application using:

```bash
python main.py
```

Choose your preferred option:

1. Local Quiz
2. Online Quiz

If the online API is unavailable, QuizCraft automatically switches to the local quiz.

## API Used

**Open Trivia Database**

https://opentdb.com/api_config.php

The application fetches multiple-choice questions using the Open Trivia Database API.

## Internship

Developed as part of my **Python Development Internship at SkillMe**.

---

**Author:** Sivakarthi Annamalai

**GitHub:** https://github.com/Sivakarthi-24

# QuizCraft – Flashcard & Quiz Trainer

QuizCraft is a Python quiz application with both a CLI (`main.py`) and a Flask web interface (`app.py`), local JSON decks (`decks.json`), Open Trivia DB support (`api.py`), progress tracking (`progress.json`), and unit tests (`test_app.py`)[cite: 1, 2, 3, 4].

## Screenshot

![QuizCraft Web Interface](screenshot.png)

## Setup & Installation

1. Open the project folder in VS Code.
2. Install required packages:

```bash
python -m pip install flask requests pytest