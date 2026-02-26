from transformers import pipeline
from transformers import AutoTokenizer, AutoModelForSequenceClassification, TrainingArguments
import torch
import torch.nn.functional as F

model_name = "distilbert-base-uncased-finetuned-sst-2-english"
model = AutoModelForSequenceClassification.from_pretrained(model_name)
tokenizer = AutoTokenizer.from_pretrained(model_name)

classifier = pipeline("sentiment-analysis",model=model,tokenizer=tokenizer)
res = classifier("I have been waiting for Hugging face for whole year!")
print(res)

## Understand more about tokens
"""sequence = "Using a Transformer network is simple"
res = tokenizer(sequence)
print(res)

tokens = tokenizer.tokenize(sequence)
print(tokens)
ids = tokenizer.convert_tokens_to_ids(tokens)
print(ids)

decoded_string = tokenizer.decode(ids)
print(decoded_string)"""

## Using pytorch
x_train = ["I have been waiting for Hugging face for whole year!","Python is great!"]
res = classifier(x_train)

batch = tokenizer(x_train, padding=True,truncation=True, max_length=512, return_tensors="pt")
print(batch)
model.to("mps")
training_args = TrainingArguments(output_dir="test_trainer", use_mps_device=True)
with torch.no_grad():
    outputs = model(**batch)
    print(outputs)
    predictions = F.softmax(outputs.logits,dim=1)
    print(predictions)
    labels = torch.argmax(predictions,dim=1)
    print(labels)