class MultimodalFusionEngine:
    def __init__(self):
        # Weights for early disease prediction based on feature importance
        self.w_nlp = 0.35
        self.w_lab = 0.40
        self.w_img = 0.25

    def fuse_predictions(self, nlp_score, lab_score, img_score):
        """Weighted multimodal disease prediction"""
        final_risk = (nlp_score * self.w_nlp) + (lab_score * self.w_lab) + (img_score * self.w_img)
        confidence = final_risk * 100
        
        if confidence < 30:
            category = "Low Risk"
        elif confidence < 70:
            category = "Medium Risk"
        else:
            category = "High Risk"
            
        return final_risk, confidence, category