from api import convert_questions
from quiz_logic import check_mc_answer, check_text_answer, load_decks


def test_text_answer_spacing_and_case():
    assert check_text_answer("  nEw   dElHi ", "New Delhi") is True
    assert check_text_answer("paris", "London") is False


def test_mc_answer():
    assert check_mc_answer("b", "B") is True
    assert check_mc_answer("a", "B") is False


def test_load_deck():
    decks = load_decks("decks.json")
    assert len(decks) >= 1
    assert "questions" in decks[0]


def test_convert_api_json(monkeypatch):
    monkeypatch.setattr("api.random.shuffle", lambda x: None)
    sample = [{
        "question": "Capital of &amp; Japan?",
        "correct_answer": "Tokyo",
        "incorrect_answers": ["Seoul", "Kyoto", "Osaka"],
    }]
    converted = convert_questions(sample)
    assert converted[0]["text"] == "Capital of & Japan?"
    assert converted[0]["answer"] == "D"