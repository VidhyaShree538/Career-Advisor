# One-Stop Personalized Career & Education Advisor

This is a full-stack AI-powered career recommendation system that helps users choose the right career path based on their skills and interests.

## Features
- **Modern Login/Register System**: Secure user authentication.
- **AI Recommendation Engine**: Uses TF-IDF and Cosine Similarity to match your profile with career paths.
- **Personalized Courses**: Suggests online courses to bridge your skill gaps.
- **Career Roadmap**: Provides a step-by-step plan for your journey.

## Tech Stack
- **Frontend**: Vanilla HTML5, CSS3 (Glassmorphism), JavaScript (ES6)
- **Backend**: Python Flask
- **Database**: SQLite (SQLAlchemy ORM)
- **ML Module**: Scikit-learn, Pandas

## How to Run

### 1. Setup Backend
1. Open a terminal in the `backend/` directory.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
3. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Seed the database (important!):
   ```bash
   python seed_db.py
   ```
6. Run the Flask server:
   ```bash
   python app.py
   ```

### 2. Setup Frontend
1. The frontend is built with Vanilla JS, so no installation is required.
2. Simply open `frontend/index.html` in your web browser.
3. Make sure the Flask backend is running on `http://127.0.0.1:5000` for the API calls to work.

## Usage
1. **Register** a new account.
2. **Sign in** with your credentials.
3. In the **Dashboard**, enter your skills (e.g., Python, Logic, Design) and interests.
4. Click **"Get Recommendations"** to see your top 3 career matches and suggested courses!
