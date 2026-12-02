import re
import nltk
import numpy as np
import pandas as pd
import joblib
import pathlib
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from sklearn.metrics.pairwise import cosine_similarity

from pathlib import Path
import joblib
# Download necessary NLTK Data
nltk.download('stopwords',quiet=True)
nltk.download('wordnet',quiet=True)
nltk.download('punkt_tab',quiet=True)

# Get the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Model directory
MODEL_DIR = BASE_DIR / "model"

# Load saved files
tourist_df = joblib.load(MODEL_DIR / "tourist.pkl")

tfidf = joblib.load(MODEL_DIR / "tfidf.pkl")

tfidf_matrix = joblib.load(
    MODEL_DIR / "tfidf_matrix.pkl"
)

stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

# Text Cleaning
def clean_text(text:str):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    tokens = word_tokenize(text)
    tokens = [lemmatizer.lemmatize(token) for token in tokens if token not in stop_words]
    return ' '.join(tokens)

# Recommendation Function

def recommend_destination(user_input:str,top_n=5):
  user_input = user_input.strip().lower()
  # Check wheather the input is exact destination name
  matching = tourist_df['destination_name'].str.lower() == user_input.lower() # return boolean result
  positions = np.flatnonzero(matching.to_numpy()) # return index
  # if destination name
  if len(positions) > 0:
    idx = positions[0]
    query_vector = tfidf_matrix[idx]

  # if state_name
  elif tourist_df['state'].fillna('').str.strip().str.casefold().eq(user_input.strip().casefold()).any():

    state_data = tourist_df[
        tourist_df['state'].fillna('').str.strip().str.casefold()
        == user_input.strip().casefold()
    ]

    return state_data[
        ['destination_name', 'state', 'environment_tags']
    ].head(top_n)
  # if input is an interset description
  else:
    cleaned_input = clean_text(user_input)
    query_vector = tfidf.transform([cleaned_input])
    idx = None
  # Calculate Simililarity with all destinations
  scores = cosine_similarity(query_vector,tfidf_matrix)[0]
  # Exclude the selected destinations itself
  if idx is not None:
    scores[idx] = -1
  # Short destinations by similarity
  sorted_indices = np.argsort(scores)[::-1]
  # Select top recommandations
  top_indices = sorted_indices[:top_n]

  # return recommandations
  results = tourist_df.iloc[top_indices].copy()
  results['similarity_score'] = scores[top_indices]
  return results[['destination_name','state','environment_tags','similarity_score']]
