import re
from collections import Counter

text = """Python is easy to learn. Python is powerful.
Students love Python because it is simple and fun!"""

words = re.findall(r"[a-z']+", text.lower())          # tokenization
stop_words = {"is", "to", "it", "and", "because"}
keywords = [w for w in words if w not in stop_words]

print("Words:", len(words))
print("Sentences:", len(re.split(r"[.!?]+\s*", text.strip())) - 1)
print("Top words:", Counter(keywords).most_common(3))

# Simple sentiment analysis with word lists
positive = {"easy", "powerful", "love", "simple", "fun", "great"}
negative = {"hard", "boring", "slow", "bad"}
review = re.findall(r"[a-z']+", input("Write a short review: ").lower())
score = sum(w in positive for w in review) - sum(w in negative for w in review)
print("Sentiment:", "positive" if score > 0 else "negative" if score < 0 else "neutral")
