## Doing sentiment analysis, data from a file
from transformers import pipeline

with open("sentiment_text") as f:
    print(f.read())

classifier = pipeline("sentiment-analysis")
res = classifier(f.read())
print(res)



