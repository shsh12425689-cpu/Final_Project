import joblib
import json
import numpy as np
import re
from config import Config

class CareerGuidanceModel:
    """Load and manage ML models for career prediction"""
    
    def __init__(self):
        self.model = None
        self.label_encoder = None
        self.tfidf_skills = None
        self.tfidf_desc = None
        self.tfidf_all = None
        self.scaler = None
        self.metadata = None
        self.loaded = False
        
    def load_models(self):
        """Load all trained models and artifacts"""
        try:
            print("🔄 Loading ML models...")
            
            # Load main model
            self.model = joblib.load(Config.BEST_MODEL_PATH)
            print("✅ Best model loaded")
            
            # Load preprocessing artifacts
            self.label_encoder = joblib.load(Config.LABEL_ENCODER_PATH)
            print("✅ Label encoder loaded")
            
            self.tfidf_skills = joblib.load(Config.TFIDF_SKILLS_PATH)
            print("✅ Skills TF-IDF vectorizer loaded")
            
            self.tfidf_desc = joblib.load(Config.TFIDF_DESC_PATH)
            print("✅ Description TF-IDF vectorizer loaded")
            
            self.tfidf_all = joblib.load(Config.TFIDF_ALL_PATH)
            print("✅ All text TF-IDF vectorizer loaded")
            
            self.scaler = joblib.load(Config.SCALER_PATH)
            print("✅ Scaler loaded")
            
            # Load metadata
            with open(Config.METADATA_PATH, 'r') as f:
                self.metadata = json.load(f)
            print("✅ Metadata loaded")
            
            self.loaded = True
            print("🎉 All models loaded successfully!\n")
            
            return True
            
        except Exception as e:
            print(f"❌ Error loading models: {str(e)}")
            self.loaded = False
            return False
    
    def clean_text(self, text):
        """Clean and preprocess text"""
        if not text or text == 'Not Specified':
            return ''
        text = str(text).lower()
        text = re.sub(r'[^a-zA-Z0-9\s,+#.]', ' ', text)
        text = re.sub(r'\s+', ' ', text)
        return text.strip()
    
    def predict_career(self, it_skills='', soft_skills='', education='', 
                      experience='', description='', query='', top_n=5):
        """
        Predict career recommendations based on user input
        
        Parameters:
        -----------
        it_skills : str
            Technical/IT skills
        soft_skills : str
            Soft skills
        education : str
            Educational background
        experience : str
            Work experience
        description : str
            Additional description
        query : str
            Career interest query
        top_n : int
            Number of recommendations
            
        Returns:
        --------
        dict : Career recommendations with confidence scores
        """
        
        if not self.loaded:
            raise Exception("Models not loaded. Call load_models() first.")
        
        try:
            # Clean inputs
            it_skills_clean = self.clean_text(it_skills)
            soft_skills_clean = self.clean_text(soft_skills)
            education_clean = self.clean_text(education)
            experience_clean = self.clean_text(experience)
            description_clean = self.clean_text(description)
            query_clean = self.clean_text(query)
            
            # Create combined features
            all_skills = f"{it_skills_clean} {soft_skills_clean}"
            all_text = f"{query_clean} {it_skills_clean} {soft_skills_clean} {education_clean} {experience_clean} {description_clean}"
            
            # Calculate numerical features
            it_count = len([s for s in it_skills.split(',') if s.strip()]) if it_skills else 0
            soft_count = len([s for s in soft_skills.split(',') if s.strip()]) if soft_skills else 0
            desc_len = len(description_clean)
            total_len = len(all_text)
            skill_len = len(all_skills)
            
            # Transform features
            skills_vec = self.tfidf_skills.transform([all_skills]).toarray()
            desc_vec = self.tfidf_desc.transform([description_clean]).toarray()
            all_vec = self.tfidf_all.transform([all_text]).toarray()
            numerical = self.scaler.transform([[it_count, soft_count, desc_len, total_len, skill_len]])
            
            # Combine features
            input_features = np.hstack([skills_vec, desc_vec, all_vec, numerical])
            
            # Get predictions
            probabilities = self.model.predict_proba(input_features)[0]
            predicted_class = self.model.predict(input_features)[0]
            
            # Get top N recommendations
            top_indices = probabilities.argsort()[-top_n:][::-1]
            
            recommendations = []
            for idx in top_indices:
                career = self.label_encoder.inverse_transform([idx])[0]
                confidence = probabilities[idx] * 100
                
                # Determine confidence level and color
                if confidence > 70:
                    level = 'High'
                    color = 'success'
                elif confidence > 40:
                    level = 'Medium'
                    color = 'warning'
                else:
                    level = 'Low'
                    color = 'info'
                
                recommendations.append({
                    'rank': len(recommendations) + 1,
                    'career': career,
                    'confidence': round(confidence, 2),
                    'confidence_level': level,
                    'color': color
                })
            
            # Get predicted career name
            predicted_career = self.label_encoder.inverse_transform([predicted_class])[0]
            
            return {
                'success': True,
                'predicted_career': predicted_career,
                'top_prediction_confidence': round(probabilities[predicted_class] * 100, 2),
                'recommendations': recommendations,
                'total_careers': len(self.label_encoder.classes_),
                'model_info': {
                    'model_name': self.metadata.get('best_model', {}).get('name', 'Unknown'),
                    'accuracy': self.metadata.get('best_model', {}).get('accuracy', 0),
                    'training_date': self.metadata.get('training_date', 'Unknown')
                }
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'recommendations': []
            }
    
    def get_all_careers(self):
        """Get list of all available career options"""
        if not self.loaded:
            return []
        return self.label_encoder.classes_.tolist()
    
    def get_model_info(self):
        """Get model metadata and statistics"""
        if not self.loaded or not self.metadata:
            return {}
        
        return {
            'project_name': self.metadata.get('project_name', 'Career Guidance System'),
            'version': self.metadata.get('version', '1.0'),
            'training_date': self.metadata.get('training_date', 'Unknown'),
            'dataset_size': self.metadata.get('dataset', {}).get('total_samples', 0),
            'num_careers': self.metadata.get('dataset', {}).get('num_classes', 0),
            'best_model': self.metadata.get('best_model', {}),
            'careers': self.metadata.get('dataset', {}).get('class_labels', [])
        }

# Global model instance
career_model = CareerGuidanceModel()
