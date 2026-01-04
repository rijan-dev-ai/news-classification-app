import pandas as pd
import joblib, os, re
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords

_lemmatizer = WordNetLemmatizer()
_stop_words = set(stopwords.words("english"))


def lemmatize_text(text: str) -> list[str]:

    text = re.sub(r'[^a-zA-Z\s]', '', text)
    tokens = text.lower().split()
    return [_lemmatizer.lemmatize(w) 
            for w in tokens 
            if w not in _stop_words or w =="not"
        ]

def raw(df: pd.DataFrame) -> pd.Series[str]:
    title = df["title"].fillna("")
    summary = df["summary"].fillna("")
    return title.str.cat(summary, sep="").str.strip()
    




