"""AI Engine for generating responses"""
import os
import json
from difflib import SequenceMatcher
from dotenv import load_dotenv

load_dotenv()

class AIEngine:
    """AI Engine for chatbot responses"""
    
    def __init__(self):
        self.faqs = self.load_faqs()
        self.openai_key = os.getenv('OPENAI_API_KEY')
        self.use_openai = bool(self.openai_key)
    
    def load_faqs(self):
        """Load FAQs from JSON file"""
        try:
            with open('data/faqs.json', 'r') as f:
                return json.load(f)
        except:
            return []
    
    def similarity_score(self, str1, str2):
        """Calculate similarity between two strings"""
        return SequenceMatcher(None, str1.lower(), str2.lower()).ratio()
    
    def find_best_match(self, user_query):
        """Find best matching FAQ for user query"""
        best_match = None
        best_score = 0
        
        for faq in self.faqs:
            score = self.similarity_score(user_query, faq.get('question', ''))
            if score > best_score:
                best_score = score
                best_match = faq
        
        return best_match, best_score
    
    def generate_response(self, user_message):
        """Generate response using AI"""
        best_match, score = self.find_best_match(user_message)
        
        if score > 0.5 and best_match:
            return f"Based on your question: {best_match.get('answer', 'I am not sure about that.')}"
        
        if self.use_openai:
            return self.generate_openai_response(user_message)
        else:
            return "I don't have information about that. Please rephrase your question or contact the college administration."
    
    def generate_openai_response(self, user_message):
        """Generate response using OpenAI API"""
        try:
            import openai
            openai.api_key = self.openai_key
            
            faq_context = json.dumps(self.faqs, indent=2)
            
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {
                        "role": "system",
                        "content": f"You are a helpful college FAQ chatbot. Here are the FAQs:\n{faq_context}"
                    },
                    {
                        "role": "user",
                        "content": user_message
                    }
                ],
                temperature=0.7,
                max_tokens=200
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            return f"Sorry, I encountered an error: {str(e)}"

# Create global AI engine instance
ai_engine = AIEngine()

def get_response(user_message):
    """Get response for user message"""
    return ai_engine.generate_response(user_message)
