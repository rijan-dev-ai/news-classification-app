import joblib, os
from preprocessing import lemmatize_text
import pandas as pd
from pathlib import Path

class NewsClassifier:
    def __init__(self, model_path: Path):
        self.model_path = model_path
        self.model = self.load_model()

    def load_model(self,):
        return joblib.load(self.model_path) 

    def predict(self, text: pd.Series[str]) -> pd.Series[str]:
        return self.model.predict(text)
    

    

        