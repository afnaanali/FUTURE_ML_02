import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Ensure required NLTK resources are downloaded
try:
    nltk.data.find('tokenizers/punkt_tab')
    nltk.data.find('corpora/stopwords')
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('punkt')
    nltk.download('punkt_tab')
    nltk.download('stopwords')
    nltk.download('wordnet')

def clean_text(text):
    """
    Cleans the input text by applying standard NLP preprocessing steps.
    """
    # 1. Lowercasing: Converts all text to lower case so 'Apple' and 'apple' are treated the same.
    text = str(text).lower()
    
    # 2. Punctuation Removal: Removes special characters and numbers, keeping only letters.
    text = re.sub(r'[^a-z\s]', '', text)
    
    # 3. Tokenization: Splits a sentence into a list of individual words (tokens).
    tokens = word_tokenize(text)
    
    # 4. Stopword Removal: Removes common words like 'is', 'the', 'and' that don't add much meaning.
    stop_words = set(stopwords.words('english'))
    tokens = [word for word in tokens if word not in stop_words]
    
    # 5. Lemmatization: Converts words to their base dictionary form (e.g., 'running' -> 'run').
    lemmatizer = WordNetLemmatizer()
    tokens = [lemmatizer.lemmatize(word) for word in tokens]
    
    # Rejoin the cleaned tokens back into a single string
    return " ".join(tokens)
