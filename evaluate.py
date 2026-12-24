"""Measure how often the bot gives the right FAQ, and how often it rightly refuses.

The "dev" questions are for choosing MIN_SCORE. The "test" questions are only for the final score.

Run:  python evaluate.py
"""
import json

from chatbot import MIN_SCORE, FaqBot
from database import create_database, get_faqs


def score(bot, questions):
    """Return (right answers, answerable questions, right refusals, off-topic questions)."""
    right = answerable = refused = off_topic = 0
    for text, expected_id in questions:
        (faq_id, _, _), similarity = bot.find(text)
        given = faq_id if similarity >= bot.min_score else None
        if expected_id is None:
            off_topic += 1
            refused += given is None
        else:
            answerable += 1
            right += given == expected_id
    return right, answerable, refused, off_topic


def main():
    create_database()
    faqs = get_faqs()
    with open("test_questions.json", encoding="utf-8") as f:
        questions = json.load(f)

    print("Choosing the minimum similarity (dev questions)")
    for value in [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40]:
        a, b, c, d = score(FaqBot(faqs, value), questions["dev"])
        print(f"  {value:.2f}: {a}/{b} answered correctly, {c}/{d} off-topic refused")

    bot = FaqBot(faqs)
    a, b, c, d = score(bot, questions["test"])
    print(f"\nFinal test with {MIN_SCORE:.2f}")
    print(f"  Answered correctly: {a}/{b}")
    print(f"  Off-topic refused:  {c}/{d}")
    print("\nMistakes to learn from:")
    for text, expected_id in questions["test"]:
        (faq_id, _, _), similarity = bot.find(text)
        given = faq_id if similarity >= bot.min_score else None
        if given != expected_id:
            print(f"  '{text}': expected {expected_id}, got {given} (closest {faq_id}, {similarity:.2f})")


if __name__ == "__main__":
    main()
