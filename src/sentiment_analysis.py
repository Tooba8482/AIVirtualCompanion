#new file for sentiment analysis on text only
import pandas as pd


from huggingface_hub import InferenceClient
import os
client = InferenceClient(token=os.getenv("HF_TOKEN"))

from transformers import pipeline
from transformers import DistilBertTokenizer, DistilBertForSequenceClassification


#using distilbert and nlp from huggingface to evalaute sentiment
p_tokenizer = DistilBertTokenizer.from_pretrained('distilbert-base-uncased-finetuned-sst-2-english')
p_model = DistilBertForSequenceClassification.from_pretrained('distilbert-base-uncased-finetuned-sst-2-english')

nlp = pipeline('sentiment-analysis', device=0, model = p_model, tokenizer = p_tokenizer)


def sentiment_analysis(prompt):

  #prev
  #results = nlp (prompt)[0]

  sentiment_results = nlp (prompt)[0]

  #sentiment = results[0]["label"]
  #confidence = results[0]["score"]

  # Handle both list and dict cases
  if isinstance(sentiment_results, list):
        result = sentiment_results[0]
  else:
        result = sentiment_results

  return result["label"], result["score"]



