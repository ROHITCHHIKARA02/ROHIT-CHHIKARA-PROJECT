"""Main Flask application for College FAQ Chatbot"""
import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from database.db import init_db, get_db
from chatbot.ai_engine import get_response
import json

load_dotenv()

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///college_faq.db')
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')

# Initialize database
init_db(app)

@app.route('/')
def index():
    """Render main chat interface"""
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Empty message'}), 400
        
        # Get AI response
        response = get_response(user_message)
        
        return jsonify({
            'status': 'success',
            'message': response,
            'user_input': user_message
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/admin')
def admin():
    """Admin dashboard"""
    return render_template('admin.html')

@app.route('/api/faqs', methods=['GET'])
def get_faqs():
    """Get all FAQs"""
    try:
        with open('data/faqs.json', 'r') as f:
            faqs = json.load(f)
        return jsonify({'faqs': faqs})
    except:
        return jsonify({'faqs': []})

@app.route('/api/faq', methods=['POST'])
def add_faq():
    """Add new FAQ"""
    try:
        data = request.get_json()
        question = data.get('question')
        answer = data.get('answer')
        category = data.get('category', 'General')
        
        with open('data/faqs.json', 'r') as f:
            faqs = json.load(f)
        
        new_faq = {
            'id': len(faqs) + 1,
            'question': question,
            'answer': answer,
            'category': category
        }
        faqs.append(new_faq)
        
        with open('data/faqs.json', 'w') as f:
            json.dump(faqs, f, indent=2)
        
        return jsonify({'status': 'success', 'faq': new_faq})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/faq/<int:faq_id>', methods=['DELETE'])
def delete_faq(faq_id):
    """Delete FAQ"""
    try:
        with open('data/faqs.json', 'r') as f:
            faqs = json.load(f)
        
        faqs = [faq for faq in faqs if faq['id'] != faq_id]
        
        with open('data/faqs.json', 'w') as f:
            json.dump(faqs, f, indent=2)
        
        return jsonify({'status': 'success'})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    app.run(debug=os.getenv('FLASK_DEBUG', True), host='0.0.0.0', port=5000)
