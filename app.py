import random
from flask import Flask, redirect, render_template_string, request, session, url_for
from api import convert_questions, fetch_questions
from quiz_logic import check_mc_answer, load_decks, load_progress, save_result

app = Flask(__name__)
app.secret_key = "quizcraft-week4-secret-key"

STYLE = """
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
  body { font-family: system-ui, sans-serif; max-width: 640px; margin: 20px auto; padding: 0 14px; background: #f5f7fa; color: #111827; }
  .card { background: #fff; padding: 18px; border-radius: 10px; margin-bottom: 14px; box-shadow: 0 2px 6px rgba(0,0,0,0.08); }
  nav { display: flex; gap: 16px; margin-bottom: 16px; font-weight: 600; }
  nav a { color: #2563eb; text-decoration: none; }
  input, select, button { width: 100%; padding: 10px; margin-top: 8px; font-size: 16px; box-sizing: border-box; }
  button { background: #2563eb; color: #fff; border: none; border-radius: 8px; cursor: pointer; font-weight: 600; }
  button:hover { background: #1d4ed8; }
  .choice { display: block; padding: 10px; border: 1px solid #cbd5e1; border-radius: 8px; margin-top: 8px; cursor: pointer; }
  .choice input { width: auto; margin-right: 8px; }
  table { width: 100%; border-collapse: collapse; }
  th, td { text-align: left; padding: 8px; border-bottom: 1px solid #e2e8f0; }
</style>
<nav><a href="/">Home</a> <a href="/stats">Stats</a></nav>
"""


@app.route("/")
def home():
    decks = load_decks("decks.json")
    return render_template_string(STYLE + """
    <div class="card">
      <h1>QuizCraft</h1>
      <form method="post" action="/start">
        <label>Your Name <input type="text" name="player" required placeholder="Enter your name"></label>
        <label>Choose Deck
          <select name="deck">
            {% for d in decks %}
              <option value="{{ d.name }}">{{ d.name }} ({{ d.questions|length }} Qs)</option>
            {% endfor %}
            <option value="__online__">Online Trivia (5 Qs)</option>
          </select>
        </label>
        <button type="submit">Start Quiz</button>
      </form>
    </div>
    """, decks=decks)


@app.route("/start", methods=["POST"])
def start():
    player = request.form.get("player", "Guest")
    chosen = request.form.get("deck")
    decks = load_decks("decks.json")

    if chosen == "__online__":
        raw = fetch_questions(5)
        questions = convert_questions(raw) if raw else list(decks[0]["questions"])
        deck_name = "Online Quiz" if raw else f"{decks[0]['name']} (Offline)"
    else:
        deck = next((d for d in decks if d["name"] == chosen), decks[0])
        questions = list(deck["questions"])
        deck_name = deck["name"]

    random.shuffle(questions)
    session["quiz"] = {
        "player": player,
        "deck": deck_name,
        "questions": questions,
        "index": 0,
        "score": 0,
        "mistakes": [],
        "saved": False,
    }
    return redirect(url_for("play"))


@app.route("/play", methods=["GET", "POST"])
def play():
    quiz = session.get("quiz")
    if not quiz:
        return redirect(url_for("home"))

    questions = quiz["questions"]
    idx = quiz["index"]

    if request.method == "POST":
        if idx < len(questions):
            q = questions[idx]
            ans = request.form.get("answer", "")
            if check_mc_answer(ans, q["answer"]):
                quiz["score"] += 1
            else:
                quiz["mistakes"].append({
                    "text": q["text"],
                    "yours": ans or "None",
                    "correct": q["answer"],
                })
            quiz["index"] += 1
            session["quiz"] = quiz
            session.modified = True
        return redirect(url_for("play"))

    if idx >= len(questions):
        return redirect(url_for("results"))

    q = questions[idx]
    return render_template_string(STYLE + """
    <div class="card">
      <p><strong>{{ deck }}</strong> — Question {{ num }} of {{ total }}</p>
      <h2>{{ q.text }}</h2>
      <form method="post">
        {% for c in q.choices %}
          <label class="choice">
            <input type="radio" name="answer" value="{{ c[0] }}" required> {{ c }}
          </label>
        {% endfor %}
        <button type="submit">{{ "Finish" if num == total else "Next" }}</button>
      </form>
    </div>
    """, deck=quiz["deck"], num=idx + 1, total=len(questions), q=q)


@app.route("/results")
def results():
    quiz = session.get("quiz")
    if not quiz:
        return redirect(url_for("home"))

    total = len(quiz["questions"])
    score = quiz["score"]

    if not quiz["saved"]:
        save_result(quiz["player"], quiz["deck"], score, total, "progress.json")
        quiz["saved"] = True
        session["quiz"] = quiz
        session.modified = True

    return render_template_string(STYLE + """
    <div class="card">
      <h1>Results</h1>
      <p><strong>Player:</strong> {{ quiz.player }} | <strong>Deck:</strong> {{ quiz.deck }}</p>
      <h2>Score: {{ score }} / {{ total }}</h2>
      {% if quiz.mistakes %}
        <h3>Mistakes</h3>
        {% for m in quiz.mistakes %}
          <p><strong>{{ m.text }}</strong><br>Your answer: {{ m.yours }} | Correct: <strong>{{ m.correct }}</strong></p>
        {% endfor %}
      {% else %}
        <p>No mistakes!</p>
      {% endif %}
      <a href="/">Play Again</a>
    </div>
    """, quiz=quiz, score=score, total=total)


@app.route("/stats")
def stats():
    records = load_progress("progress.json")
    summary = {}
    for r in records:
        name = r["player"]
        entry = summary.setdefault(name, {"player": name, "attempts": 0, "best": 0, "total": r["total"]})
        entry["attempts"] += 1
        if r["score"] >= entry["best"]:
            entry["best"] = r["score"]
            entry["total"] = r["total"]

    return render_template_string(STYLE + """
    <div class="card">
      <h1>Stats</h1>
      {% if rows %}
        <table>
          <tr><th>Player</th><th>Attempts</th><th>Best Score</th></tr>
          {% for row in rows %}
            <tr><td>{{ row.player }}</td><td>{{ row.attempts }}</td><td>{{ row.best }}/{{ row.total }}</td></tr>
          {% endfor %}
        </table>
      {% else %}
        <p>No attempts yet.</p>
      {% endif %}
    </div>
    """, rows=list(summary.values()))