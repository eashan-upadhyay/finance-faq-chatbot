# Finance FAQ Chatbot

A small Python chatbot that answers common business finance questions from a list of 25 FAQs. If nothing is close enough, it says it doesn't know instead of guessing.

I made this as a learning project while studying AI and Data Science.

## Example

```
You: how do I calculate profit
Bot: Profit is what is left after you subtract all costs from revenue. ...

You: who won the cricket match
Bot: Sorry, I don't have an answer for that. Try asking about business finance basics.
```

## How it works

1. The FAQs are stored in a **SQLite** database and read with SQL.
2. **TF-IDF** turns each FAQ into numbers, giving rare words more weight than common ones.
3. **Cosine similarity** finds the FAQ closest to the user's question.
4. If the similarity is below 0.20, the bot says it doesn't know.

It does not use a large language model. It finds an existing answer, so it cannot make one up.

## Results

`evaluate.py` runs 28 test questions that were not used to choose the 0.20 limit:

| Test | Result |
|---|---|
| Finance questions matched to the right FAQ | 14 of 20 |
| Off-topic questions refused | 8 of 8 |

**Main weakness:** it matches words, not meaning. "Clients keep paying me late" fails because the FAQ says "customers" and "invoices". "What is the capital of France?" wrongly brings up working capital, because both contain the word "capital".

## Run it

```
pip install -r requirements.txt
python chatbot.py
python evaluate.py
```

To add a question, edit `faqs.json` and run it again.

## Next steps

- Match by meaning using sentence embeddings
- Let a language model rephrase the answers it finds, and compare the results

## Notes

The FAQs are general information, not financial advice. The code, FAQs and test questions were written with help from Claude, an AI assistant.
