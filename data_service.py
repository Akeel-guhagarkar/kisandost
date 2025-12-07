import json
import logging
from typing import Dict, List, Any

class DataService:
    """Service for managing agricultural data"""
    
    def __init__(self):
        self.data = self._load_agricultural_data()
    
    def _load_agricultural_data(self) -> Dict[str, Any]:
        """Load agricultural data from JSON file"""
        try:
            with open('agricultural_data.json', 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            logging.error("Agricultural data file not found")
            return self._get_default_data()
        except json.JSONDecodeError:
            logging.error("Invalid JSON in agricultural data file")
            return self._get_default_data()
    
    def _get_default_data(self) -> Dict[str, Any]:
        """Return default data structure"""
        return {
            "languages": {
                "english": {"welcome_message": "Welcome to Kisan Dost!"},
                "hindi": {"welcome_message": "किसान दोस्त में आपका स्वागत है!"},
                "marathi": {"welcome_message": "किसान मित्रामध्ये तुमचे स्वागत आहे!"}
            },
            "government_schemes": {"current": [], "upcoming": []},
            "ngos": [],
            "bank_services": {"schemes": [], "loans": []},
            "crops": []
        }
    
    def get_language_data(self, language: str = 'english') -> Dict[str, str]:
        """Get language-specific text data"""
        return self.data.get('languages', {}).get(language, self.data['languages']['english'])
    
    def get_government_schemes(self) -> Dict[str, List[Dict]]:
        """Get government schemes data"""
        return self.data.get('government_schemes', {"current": [], "upcoming": []})
    
    def get_bank_services(self) -> Dict[str, List[Dict]]:
        """Get bank services data"""
        return self.data.get('bank_services', {"schemes": [], "loans": []})
    
    def get_ngos(self) -> List[Dict]:
        """Get NGO data"""
        return self.data.get('ngos', [])
    
    def get_crops(self) -> List[str]:
        """Get available crops list"""
        return self.data.get('crops', [])
    
    def filter_schemes_by_crops(self, schemes: List[Dict], user_crops: List[str]) -> List[Dict]:
        """Filter schemes based on user's crops"""
        if not user_crops:
            return schemes
        
        filtered_schemes = []
        for scheme in schemes:
            scheme_crops = scheme.get('crops', ['all'])
            if 'all' in scheme_crops or any(crop in scheme_crops for crop in user_crops):
                filtered_schemes.append(scheme)
        
        return filtered_schemes
    
    def get_schemes_for_user(self, user_crops: List[str]) -> Dict[str, List[Dict]]:
        """Get schemes filtered for specific user crops"""
        schemes = self.get_government_schemes()
        
        return {
            'current': self.filter_schemes_by_crops(schemes['current'], user_crops),
            'upcoming': self.filter_schemes_by_crops(schemes['upcoming'], user_crops)
        }
    
    def search_schemes(self, query: str) -> List[Dict]:
        """Search schemes by query"""
        schemes = self.get_government_schemes()
        all_schemes = schemes['current'] + schemes['upcoming']
        
        query = query.lower()
        results = []
        
        for scheme in all_schemes:
            if (query in scheme.get('name', '').lower() or 
                query in scheme.get('description', '').lower() or
                query in scheme.get('benefits', '').lower()):
                results.append(scheme)
        
        return results
    
    def search_bank_services(self, query: str) -> Dict[str, List[Dict]]:
        """Search bank services by query"""
        bank_data = self.get_bank_services()
        query = query.lower()
        
        filtered_schemes = []
        filtered_loans = []
        
        for scheme in bank_data['schemes']:
            if (query in scheme.get('name', '').lower() or 
                query in scheme.get('purpose', '').lower() or
                query in scheme.get('bank', '').lower()):
                filtered_schemes.append(scheme)
        
        for loan in bank_data['loans']:
            if (query in loan.get('name', '').lower() or 
                query in loan.get('description', '').lower() or
                query in loan.get('bank', '').lower()):
                filtered_loans.append(loan)
        
        return {
            'schemes': filtered_schemes,
            'loans': filtered_loans
        }
