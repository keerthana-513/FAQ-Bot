# CodeAlpha_FAQChatbot

Task 2 of the CodeAlpha Artificial Intelligence Internship.

A chatbot that answers frequently asked questions about the CodeAlpha AI internship (tasks, deadlines, submission, certificates, contacts). It finds the FAQ most similar to the user's question and replies with its answer.

## Features
- 17 FAQs, each with several paraphrased questions to improve matching (`faqs.json`)
- NLP preprocessing with NLTK: lowercasing, tokenization, punctuation and stopword removal, lemmatization
- TF-IDF vectors (unigrams + bigrams) and cosine similarity to find the best match
- Confidence threshold: if no FAQ is similar enough, the bot says it is not sure and shares contact details
- Greeting, thanks and goodbye handling
- Chat interface built with Streamlit, with an optional match-score display

## Tech Stack
Python, NLTK, scikit-learn, Streamlit

## Project Structure
```
app.py          Streamlit chat UI
chatbot.py      Preprocessing + matching engine
faqs.json       FAQ data (question, variants, answer)
requirements.txt
```

## Run Locally
```bash
git clone https://github.com/keerthana-513/CodeAlpha_FAQChatbot.git
cd CodeAlpha_FAQChatbot
pip install -r requirements.txt
python -m streamlit run app.py
```
NLTK data (punkt_tab, stopwords, wordnet) downloads automatically on the first run, so an internet connection is needed once.

## How It Works
1. Each FAQ question and its variants are preprocessed and converted into TF-IDF vectors.
2. The user's message goes through the same preprocessing.
3. Cosine similarity compares the message with every stored question.
4. The answer of the best match is shown if its score is at least 0.25, otherwise a fallback reply is shown.

## Adding Your Own FAQs
Edit `faqs.json` and add entries in the same format. No code changes are needed.

## Author
<Your Name> - CodeAlpha AI Intern
