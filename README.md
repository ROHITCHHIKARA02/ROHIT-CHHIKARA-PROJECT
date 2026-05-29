# College FAQ Chatbot

An AI-powered chatbot that answers predefined college FAQs with GUI/Web interface and database integration.

## Features
- Answer predefined college questions
- Web interface (Flask)
- Database integration (SQLite)
- AI-powered responses (OpenAI/Hugging Face)
- Admin panel to manage FAQs

## Project Structure
```
college-faq-chatbot/
├── app.py                 # Flask application
├── config.py              # Configuration
├── requirements.txt       # Python dependencies
├── database/
│   ├── __init__.py
│   ├── db.py             # Database setup
│   └── models.py         # Database models
├── chatbot/
│   ├── __init__.py
│   ├── ai_engine.py      # AI integration
│   └── responses.py      # Response generation
├── templates/
│   ├── base.html         # Base template
│   ├── index.html        # Chat interface
│   └── admin.html        # Admin panel
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
└── data/
    └── faqs.json         # FAQ database
```

## Installation

1. Clone the repository
```bash
git clone https://github.com/ROHITCHHIKARA02/ROHIT-CHHIKARA-PROJECT.git
cd ROHIT-CHHIKARA-PROJECT
```

2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Set environment variables
```bash
cp .env.example .env
# Edit .env with your API keys
```

5. Initialize database
```bash
python -c "from database.db import init_db; init_db()"
```

6. Run the application
```bash
python app.py
```

Access the chatbot at `http://localhost:5000`

## Technologies Used
- **Backend**: Flask (Python)
- **Database**: SQLite
- **Frontend**: HTML, CSS, JavaScript
- **AI**: OpenAI API / Hugging Face
- **Additional**: Flask-SQLAlchemy, python-dotenv

## Usage

### For Users
- Visit the web interface
- Type your college-related questions
- Get instant AI-powered responses

### For Admins
- Access admin panel at `/admin`
- Add, edit, or delete FAQs
- View chat history and analytics

## API Endpoints
- `GET /` - Main chat interface
- `POST /api/chat` - Send message to chatbot
- `GET /admin` - Admin dashboard
- `POST /admin/faq` - Add FAQ
- `PUT /admin/faq/<id>` - Update FAQ
- `DELETE /admin/faq/<id>` - Delete FAQ

## Development

### Adding New FAQs
Edit `data/faqs.json` or use the admin panel

### Improving AI Responses
Modify `chatbot/ai_engine.py` with better prompts or models

### Customizing UI
Edit templates in `templates/` and styles in `static/css/`

## License
MIT
