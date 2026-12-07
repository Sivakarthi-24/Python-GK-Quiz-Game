import json
import os


def check_text_answer(user_answer, expected_answer):
    """Ignore extra spaces and letter case."""
    clean_user = " ".join(str(user_answer).split()).lower()
    clean_expected = " ".join(str(expected_answer).split()).lower()
    return clean_user == clean_expected


def check_mc_answer(user_choice, correct_letter):
    """Compare multiple-choice letter like 'a' with 'A'."""
    if not user_choice or not correct_letter:
        return False
    return str(user_choice).strip().upper()[0] == str(correct_letter).strip().upper()[0]


def load_decks(filepath="decks.json"):
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f).get("decks", [])


def load_progress(filepath="progress.json"):
    if not os.path.exists(filepath):
        return []
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data if isinstance(data, list) else []


def save_result(player, deck, score, total, filepath="progress.json"):
    records = load_progress(filepath)
    records.append({
        "player": (player or "").strip() or "Guest",
        "deck": deck,
        "score": score,
        "total": total,
    })
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)
    return records