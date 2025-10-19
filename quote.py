import requests
import random

url = "https://type.fit/api/quotes"
response = requests.get(url).json()

quote = random.choice(response)
print("\n✨ Inspirational Quote ✨")
print(f"“{quote['text']}”")
print(f"– {quote['author'] or 'Unknown'}")
