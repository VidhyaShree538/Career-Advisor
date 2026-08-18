from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
import os
from ml_model import get_recommendations

# Configure Flask to serve static files from the frontend directory
app = Flask(__name__, static_folder='../frontend', static_url_path='')
CORS(app)

# Database Configuration
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'database.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'career-advisor-secret-key'

db = SQLAlchemy(app)

# Models
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)
    skills = db.Column(db.String(500), default='')
    interests = db.Column(db.String(500), default='')
    education = db.Column(db.String(200), default='')

class Career(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    required_skills = db.Column(db.String(500), nullable=False)
    salary = db.Column(db.String(100))
    description = db.Column(db.Text)
    job_outlook = db.Column(db.String(200))
    responsibilities = db.Column(db.Text)
    category = db.Column(db.String(50), default='General')

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    platform = db.Column(db.String(100))
    skills_covered = db.Column(db.String(500))

# Initialize Database
with app.app_context():
    db.create_all()

# Routes

# Serve Frontend - Index
@app.route('/', methods=['GET'])
def home():
    return send_from_directory(app.static_folder, 'index.html')

# Catch-all route to serve other static files or HTML files
@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory(app.static_folder, path)

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "message": "Career Advisor API is running"}), 200

@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.json
    if User.query.filter_by(email=data['email']).first():
        return jsonify({"message": "User already exists"}), 400
    
    new_user = User(
        name=data['name'],
        email=data['email'],
        password=data['password'],
        education=data.get('education', '')
    )
    db.session.add(new_user)
    db.session.commit()
    return jsonify({"message": "User registered successfully"}), 201

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.json
    user = User.query.filter_by(email=data['email'], password=data['password']).first()
    if user:
        return jsonify({
            "message": "Login successful",
            "user": {
                "id": user.id,
                "name": user.name,
                "email": user.email,
                "skills": user.skills,
                "interests": user.interests,
                "education": user.education
            }
        }), 200
    return jsonify({"message": "Invalid credentials"}), 401

@app.route('/api/profile/update', methods=['POST'])
def update_profile():
    data = request.json
    user = User.query.get(data['user_id'])
    if not user:
        return jsonify({"message": "User not found"}), 404
    
    user.skills = data.get('skills', user.skills)
    user.interests = data.get('interests', user.interests)
    user.education = data.get('education', user.education)
    db.session.commit()
    return jsonify({"message": "Profile updated successfully"}), 200

@app.route('/api/recommend', methods=['POST'])
def recommend():
    data = request.json
    user_id = data.get('user_id')
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({"message": "User not found"}), 404
    
    careers = Career.query.all()
    # Build rich profile string from user education + skills + interests
    user_profile = f"{user.education} {user.skills} {user.interests}"
    # get_recommendations now uses the real CSV dataset for AI matching
    recommendations = get_recommendations(user_profile, careers)

    
    # Suggest courses based on recommended careers
    suggested_courses = []
    for rec in recommendations:
        skills_list = [s.strip().lower() for s in rec['required_skills'].split(',')]
        matched_courses = Course.query.all()
        for course in matched_courses:
            course_skills = [s.strip().lower() for s in course.skills_covered.split(',')]
            if any(skill in course_skills for skill in skills_list):
                if course.name not in [c['name'] for c in suggested_courses]:
                    suggested_courses.append({
                        "name": course.name,
                        "platform": course.platform,
                        "skills": course.skills_covered
                    })

    return jsonify({
        "recommendations": recommendations,
        "courses": suggested_courses[:5]
    }), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)
