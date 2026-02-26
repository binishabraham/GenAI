## AWS sagemaker usage
import json
import boto3
import numpy as np
sequence, candidate_labels = "one day I will see the world", ['travel', 'cooking', 'dancing']
newline = '\n'
bold = '\033[1m'
unbold = '\033[0m'

def query_endpoint(input_json):
    endpoint_name = 'jumpstart-dft-hf-zstc-facebook-bart-20250409-145626'
    client = boto3.client('runtime.sagemaker')
    response = client.invoke_endpoint(EndpointName=endpoint_name, ContentType='application/json', Body=input_json)
    return response

def parse_response(query_response):
    model_predictions = json.loads(query_response['Body'].read())
    scores = model_predictions['scores']
    labels = model_predictions['labels']
    predicted_label_index = np.argmax(scores)
    predicted_label = labels[predicted_label_index]
    return labels,scores, predicted_label
input_query = json.dumps({'sequences':sequence, 'candidate_labels':candidate_labels})
query_response = query_endpoint(input_query)
labels, scores, predicted_label = parse_response(query_response)

print(f"Inference:{newline}"
      f"Sequence: {bold}{sequence}{unbold}{newline}"
      f"Labels: {bold}{labels}{unbold}{newline}"
      f"Scores: {bold}{scores}{unbold}{newline}"
      f"Predicted Label: {bold}{predicted_label}{unbold}{newline}")
ml_sequence, ml_candidate_labels = "one day I will see the world", ['travel', 'cooking', 'dancing', 'exploration']

ml_input_query = json.dumps({'sequences':ml_sequence, 'candidate_labels':ml_candidate_labels, 'multi_class':True})
ml_query_response = query_endpoint(ml_input_query)
ml_labels, ml_scores, _ = parse_response(ml_query_response)

print(f"Inference:{newline}"
      f"Sequence: {bold}{sequence}{unbold}{newline}"
      f"Labels: {bold}{labels}{unbold}{newline}"
      f"Multi-label scores: {bold}{ml_scores}{unbold}{newline}")