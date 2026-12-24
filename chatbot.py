"""A small finance FAQ chatbot that finds the closest FAQ, or says it doesn't know.

Run:  python chatbot.py
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from database import create_database, get_faqs

MIN_SCORE = 0.20       # below this the bot says "I don't know" (chosen with evaluate.py)
DONT_KNOW = "Sorry, I don't have an answer for that. Try asking about business finance basics."


class FaqBot:
    def __init__(self, faqs, min_score=MIN_SCORE):
        self.faqs = faqs
        self.min_score = min_score
        # The question is added twice so that it counts more than the answer
        texts = [f"{question} {question} {answer}" for _, question, answer in faqs]
        # TF-IDF turns each text into numbers. Rare words count more than common ones.
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), sublinear_tf=True)
        self.faq_vectors = self.vectorizer.fit_transform(texts)

    def find(self, user_question):
        """Return (best matching FAQ, similarity from 0 to 1)."""
        vector = self.vectorizer.transform([user_question])
        scores = cosine_similarity(vector, self.faq_vectors)[0]
        best = scores.argmax()
        return self.faqs[best], float(scores[best])

    def answer(self, user_question):
        (_, question, answer), score = self.find(user_question)
        if score < self.min_score:
            return DONT_KNOW
        return f"{answer}\n   (matched: \"{question}\", similarity {score:.2f})"


def main():
    create_database()
    bot = FaqBot(get_faqs())
    print("Finance FAQ bot. Ask a question, or type 'quit' to stop.")
    print("General information only, not financial advice.\n")
    while True:
        text = input("You: ").strip()
        if text.lower() in {"quit", "exit"}:
            break
        if text:
            print("Bot:", bot.answer(text), "\n")


if __name__ == "__main__":
    main()
