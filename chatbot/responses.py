"""Response generation utilities"""
import json
from datetime import datetime

class ResponseGenerator:
    """Generate structured responses"""
    
    @staticmethod
    def success_response(message, data=None):
        """Create success response"""
        response = {
            'status': 'success',
            'message': message,
            'timestamp': datetime.now().isoformat()
        }
        if data:
            response['data'] = data
        return response
    
    @staticmethod
    def error_response(error, details=None):
        """Create error response"""
        response = {
            'status': 'error',
            'error': error,
            'timestamp': datetime.now().isoformat()
        }
        if details:
            response['details'] = details
        return response
    
    @staticmethod
    def chat_response(bot_message, user_input, metadata=None):
        """Create chat response"""
        response = {
            'status': 'success',
            'bot_message': bot_message,
            'user_input': user_input,
            'timestamp': datetime.now().isoformat()
        }
        if metadata:
            response['metadata'] = metadata
        return response
