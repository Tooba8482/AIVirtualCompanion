import sys
import os

# Add the folder that contains 'src' to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
#from src.sentiment_analysis 
from src.sentiment_analysis import sentiment_analysis

def route_query(query):
    label, score = sentiment_analysis(query)

    # print to screen for debugging
    print(f"Sentiment → {label} ({score:.2f})")

    if label == "NEGATIVE" and score > 0.7:
        return "rag"
    else:
        return "normal"
    
