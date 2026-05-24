import os
import numpy as np
from PIL import Image
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import img_to_array

class MedicalImageCNN:
    def __init__(self):
        # 1. Get the path to your saved_models folder
        base_dir = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.join(base_dir, 'saved_models', 'vision_cnn_model.h5')
        
        # 2. Load the trained CNN brain into memory
        self.model = load_model(model_path)

    def predict_risk(self, image_file):
        """Analyzes an uploaded X-ray image and returns a real ML risk probability"""
        try:
            # 1. Open the image uploaded in Streamlit
            img = Image.open(image_file).convert('RGB')
            
            # 2. Resize it exactly like we did in Colab training
            img = img.resize((224, 224))
            
            # 3. Convert image to numbers and add a "batch" dimension
            arr = img_to_array(img)
            arr = np.expand_dims(arr, axis=0) / 255.0 
            
            # 4. Predict the probability of Disease/Pneumonia
            prediction = self.model.predict(arr)
            
            # 5. Extract the risk probability
            return float(prediction[0][0])
            
        except Exception as e:
            print(f"Error predicting image risk: {e}")
            return 0.0