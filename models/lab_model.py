import joblib
import pandas as pd
import os

class LabAnalysisModel:
    def __init__(self):
        # Locate the saved_models folder relative to this file
        base_dir = os.path.dirname(os.path.abspath(__file__))
        
        # Load the Random Forest brain and the exact columns it expects
        self.model = joblib.load(os.path.join(base_dir, 'saved_models', 'lab_rf_model.pkl'))
        self.expected_cols = joblib.load(os.path.join(base_dir, 'saved_models', 'expected_lab_columns.pkl'))

    def predict_risk(self, df: pd.DataFrame):
        try:
            # 1. Convert any text categories into numbers (One-Hot Encoding)
            df_encoded = pd.get_dummies(df, drop_first=True)
            
            # 2. Align the uploaded CSV's columns to perfectly match the training data
            # Missing columns get filled with 0s, extra columns get dropped to prevent crashes
            df_aligned = df_encoded.reindex(columns=self.expected_cols, fill_value=0)
            
            # 3. Predict and extract the disease probability (index 1 is the 'Sick' probability)
            prediction = self.model.predict_proba(df_aligned)
            return float(prediction[0][1])
            
        except Exception as e:
            print(f"Lab Model Error: {e}")
            return 0.0