import os
import json
import logging
from typing import Dict, List, Any, Optional
from openai import OpenAI

class AIService:
    """Service for AI-powered recommendations and analysis"""
    
    def __init__(self):
        self.openai_api_key = os.environ.get("OPENAI_API_KEY")
        if self.openai_api_key:
            self.client = OpenAI(api_key=self.openai_api_key)
        else:
            self.client = None
            logging.warning("OpenAI API key not found. AI features will be limited.")
    
    def get_user_recommendations(self, user) -> Dict[str, Any]:
        """Get AI-powered recommendations for a user"""
        if not self.client:
            return self._get_default_recommendations(user)
        
        try:
            user_crops = json.loads(user.crops) if user.crops else []
            
            prompt = f"""
            Analyze this farmer's profile and provide personalized recommendations:
            
            Farmer Profile:
            - Name: {user.name}
            - Location: {user.village}, {user.district}, {user.state}
            - Land Size: {user.land_size} acres
            - Crops: {', '.join(user_crops)}
            - Language: {user.language}
            
            Provide recommendations in JSON format with these categories:
            1. priority_schemes: Top 3 government schemes most relevant
            2. loan_recommendations: Top 3 bank loans/schemes suitable
            3. ngo_support: Relevant NGO services
            4. farming_tips: 3 practical farming tips
            5. seasonal_advice: Current season recommendations
            
            Return as JSON object.
            """
            
            # the newest OpenAI model is "gpt-4o" which was released May 13, 2024.
            # do not change this unless explicitly requested by the user
            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": "You are an expert agricultural advisor specializing in Indian farming practices, government schemes, and financial services."},
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"},
                max_tokens=1500
            )
            
            recommendations = json.loads(response.choices[0].message.content)
            return recommendations
            
        except Exception as e:
            logging.error(f"AI recommendation error: {e}")
            return self._get_default_recommendations(user)
    
    def get_scheme_recommendations(self, user) -> Dict[str, Any]:
        """Get scheme-specific recommendations"""
        if not self.client:
            return self._get_default_scheme_recommendations(user)
        
        try:
            user_crops = json.loads(user.crops) if user.crops else []
            
            prompt = f"""
            Recommend the most suitable government schemes for this farmer:
            
            Profile: {user.land_size} acres in {user.state}, growing {', '.join(user_crops)}
            
            Focus on:
            1. Crop insurance schemes
            2. Subsidy programs
            3. Technology adoption schemes
            4. Income support programs
            
            Return top 5 recommendations in JSON format:
            {{"scheme_recommendations": [
                {{"scheme_name": "name", "priority": "high/medium/low", "reason": "explanation"}}
            ]}}
            """
            
            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": "You are an expert on Indian government agricultural schemes."},
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"}
            )
            
            return json.loads(response.choices[0].message.content)
            
        except Exception as e:
            logging.error(f"Scheme recommendation error: {e}")
            return self._get_default_scheme_recommendations(user)
    
    def get_loan_recommendations(self, user) -> Dict[str, Any]:
        """Get loan and financial service recommendations"""
        if not self.client:
            return self._get_default_loan_recommendations(user)
        
        try:
            user_crops = json.loads(user.crops) if user.crops else []
            
            prompt = f"""
            Recommend suitable agricultural loans and financial services:
            
            Farmer: {user.land_size} acres, crops: {', '.join(user_crops)}, location: {user.state}
            
            Consider:
            1. Crop loans for seasonal needs
            2. Equipment financing
            3. Long-term investment loans
            4. Credit card facilities
            
            Return recommendations in JSON:
            {{"loan_recommendations": [
                {{"service_name": "name", "bank": "bank", "priority": "level", "reason": "why suitable"}}
            ]}}
            """
            
            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": "You are an expert on agricultural finance and banking services in India."},
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"}
            )
            
            return json.loads(response.choices[0].message.content)
            
        except Exception as e:
            logging.error(f"Loan recommendation error: {e}")
            return self._get_default_loan_recommendations(user)
    
    def analyze_feedback_sentiment(self, feedback_text: str) -> Dict[str, Any]:
        """Analyze sentiment of user feedback"""
        if not self.client or not feedback_text:
            return {"sentiment": "neutral", "confidence": 0.5}
        
        try:
            prompt = f"""
            Analyze the sentiment of this farmer feedback:
            "{feedback_text}"
            
            Return JSON with:
            - sentiment: "positive", "negative", or "neutral"
            - confidence: 0.0 to 1.0
            - key_points: list of main concerns or appreciations
            """
            
            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": "You are an expert at analyzing agricultural service feedback."},
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"}
            )
            
            return json.loads(response.choices[0].message.content)
            
        except Exception as e:
            logging.error(f"Sentiment analysis error: {e}")
            return {"sentiment": "neutral", "confidence": 0.5}
    
    def _get_default_recommendations(self, user) -> Dict[str, Any]:
        """Fallback recommendations when AI is not available"""
        user_crops = json.loads(user.crops) if user.crops else []
        
        return {
            "priority_schemes": [
                {"scheme_name": "PM-KISAN", "priority": "high", "reason": "Direct income support for all farmers"},
                {"scheme_name": "Pradhan Mantri Fasal Bima Yojana", "priority": "high", "reason": "Crop insurance protection"},
                {"scheme_name": "Kisan Credit Card", "priority": "medium", "reason": "Credit facility for agricultural needs"}
            ],
            "loan_recommendations": [
                {"service_name": "Kisan Credit Card", "bank": "SBI", "priority": "high", "reason": "Low interest agricultural credit"},
                {"service_name": "Crop Loan", "bank": "HDFC", "priority": "medium", "reason": "Seasonal crop financing"}
            ],
            "farming_tips": [
                "Use soil testing to optimize fertilizer application",
                "Adopt water-efficient irrigation methods",
                "Consider crop rotation for soil health"
            ],
            "seasonal_advice": "Focus on winter crop preparation and soil management"
        }
    
    def _get_default_scheme_recommendations(self, user) -> Dict[str, Any]:
        """Default scheme recommendations"""
        return {
            "scheme_recommendations": [
                {"scheme_name": "PM-KISAN", "priority": "high", "reason": "Universal income support"},
                {"scheme_name": "Crop Insurance", "priority": "high", "reason": "Risk protection"}
            ]
        }
    
    def _get_default_loan_recommendations(self, user) -> Dict[str, Any]:
        """Default loan recommendations"""
        return {
            "loan_recommendations": [
                {"service_name": "Kisan Credit Card", "bank": "SBI", "priority": "high", "reason": "Basic agricultural credit needs"}
            ]
        }
