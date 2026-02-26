from transformers import pipeline
from transformers import TrOCRProcessor, VisionEncoderDecoderModel,DistilBertTokenizer, DistilBertModel
## For sentiment analysis
#classifier = pipeline("sentiment-analysis")
#res = classifier(" I have been waiting for Hugging face for whole year!")
#print(res)

## For classifying the text
"""classifier = pipeline("zero-shot-classification")
res = classifier(" This is a course about transformers",candidate_labels = ["education","news","politics"])
print(res)"""

######### Above code does the following######### 
#Pipeline performs 3  things
#1. Perform pre processing - Applying a tokenizer and give it to Model 
#2. Apply the model
#3. Post processing - print the results

## Generating text - Not working
generator = pipeline("text-generation",model="distilgpt2")
res = generator(" Tn this course we will teach you how to",
                max_length=30,
                num_return_sequences=2, )
print(res)

## Generate text from an image using Riksarkivet/satrn_htr
#processor = TrOCRProcessor.from_pretrained('microsoft/trocr-base-handwritten')
#model = VisionEncoderDecoderModel.from_pretrained('microsoft/trocr-base-handwritten')
#pixel_values = processor(images="image.jpeg", return_tensors="pt").pixel_values

#generated_ids = model.generate(pixel_values)
#generated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]


