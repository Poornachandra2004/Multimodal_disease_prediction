import joblib
import os
import re

class ClinicalNLPModel:
    def __init__(self):
        # Locate the saved_models folder
        base_dir = os.path.dirname(os.path.abspath(__file__))
        
        # Load the vocabulary translator and the NLP classification model
        self.vectorizer = joblib.load(os.path.join(base_dir, 'saved_models', 'tfidf_vectorizer.pkl'))
        self.model = joblib.load(os.path.join(base_dir, 'saved_models', 'nlp_lr_model.pkl'))

    def clean_text(self, text):
        """Strips out special characters and makes everything lowercase"""
        text = str(text).lower()
        return re.sub(r'\W+', ' ', text).strip()

    def predict_risk(self, text: str):
        try:
            # 1. Clean the doctor's note
            cleaned_text = self.clean_text(text)
            
            # 2. Translate the text into math using the vocabulary we learned in Colab
            text_vectorized = self.vectorizer.transform([cleaned_text])
            
            # 3. Predict the probability of a severe/high-risk specialty
            prediction = self.model.predict_proba(text_vectorized)
            return float(prediction[0][1])
            
        except Exception as e:
            print(f"NLP Model Error: {e}")
            return 0.0