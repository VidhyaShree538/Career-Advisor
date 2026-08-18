from app import app, db, Career, Course

careers_data = [
    # --- SOFTWARE / IT ---
    {
        "name": "Software Developer", 
        "category": "Software",
        "required_skills": "Python, Logic, DSA, Java, C++, Software Engineering", 
        "salary": "$80k - $150k", 
        "description": "Develop and maintain software systems using computer science principles.",
        "job_outlook": "Growing at 22%",
        "responsibilities": "Design, develop, and maintain code quality."
    },
    {
        "name": "Web Developer", 
        "category": "Software",
        "required_skills": "HTML, CSS, JavaScript, React, Node.js, Web Development", 
        "salary": "$70k - $130k", 
        "description": "Build and maintain websites and web applications.",
        "job_outlook": "Growing at 23%",
        "responsibilities": "Develop frontend and backend web components."
    },
    {
        "name": "App Developer", 
        "category": "Software",
        "required_skills": "Flutter, React Native, Swift, Kotlin, Mobile App Development", 
        "salary": "$75k - $140k", 
        "description": "Develop applications for mobile devices.",
        "job_outlook": "Growing at 25%",
        "responsibilities": "Design and build mobile applications."
    },
    {
        "name": "Data Scientist", 
        "category": "Software",
        "required_skills": "Python, Statistics, Machine Learning, SQL, Data Science", 
        "salary": "$90k - $160k", 
        "description": "Analyze and interpret complex data to help organizations make decisions.",
        "job_outlook": "Growing at 36%",
        "responsibilities": "Identify patterns and develop predictive models."
    },
    {
        "name": "AI/ML Engineer", 
        "category": "Software",
        "required_skills": "Python, Deep Learning, PyTorch, TensorFlow, AI, Machine Learning", 
        "salary": "$100k - $180k", 
        "description": "Design and implement AI models and machine learning systems.",
        "job_outlook": "Growing at 40%",
        "responsibilities": "Develop AI algorithms and maintain ML pipelines."
    },
    {
        "name": "Cybersecurity Analyst", 
        "category": "Software",
        "required_skills": "Networking, Ethical Hacking, Risk Management, Cybersecurity", 
        "salary": "$85k - $140k", 
        "description": "Protect an organization's computer networks and systems.",
        "job_outlook": "Growing at 35%",
        "responsibilities": "Monitor networks and conduct penetration testing."
    },

    # --- BIOLOGY / MEDICAL ---
    {
        "name": "Bioinformatics Scientist", 
        "category": "Biology",
        "required_skills": "Biology, Python, Data Analysis, Genetics, PCB", 
        "salary": "$95k - $150k", 
        "description": "Apply computer science and statistics to biological research.",
        "job_outlook": "Growing at 15%",
        "responsibilities": "Analyze biological data and genomic sequences."
    },
    {
        "name": "Biomedical Engineer", 
        "category": "Biology",
        "required_skills": "Biology, Maths, Engineering, Physics, Bio-Maths", 
        "salary": "$85k - $150k", 
        "description": "Combine engineering principles with biological sciences.",
        "job_outlook": "Growing at 10%",
        "responsibilities": "Design artificial organs and medical machines."
    },
    {
        "name": "Geneticist", 
        "category": "Biology",
        "required_skills": "Biology, Genetics, DNA Analysis, PCB", 
        "salary": "$70k - $140k", 
        "description": "Study genes and their inheritance.",
        "job_outlook": "Growing at 16%",
        "responsibilities": "Conduct genetic research and testing."
    },

    # --- COMMERCE / FINANCE ---
    {
        "name": "Chartered Accountant", 
        "category": "Commerce",
        "required_skills": "Accounting, Finance, Taxation, Commerce", 
        "salary": "$60k - $140k", 
        "description": "Manage financial records and provide advice.",
        "job_outlook": "Growing at 7%",
        "responsibilities": "Audit financial statements and prepare taxes."
    },
    {
        "name": "Investment Banker", 
        "category": "Commerce",
        "required_skills": "Finance, Valuation, Excel, Commerce", 
        "salary": "$100k - $250k", 
        "description": "Manage financial transactions and raise capital.",
        "job_outlook": "Growing at 10%",
        "responsibilities": "Create financial models and advise clients."
    }
]

courses_data = [
    {"name": "Python Full Stack Development", "platform": "Udemy", "skills_covered": "Python, Django, React, Software Developer"},
    {"name": "Advanced React & Node Course", "platform": "Coursera", "skills_covered": "HTML, CSS, JavaScript, React, Web Developer"},
    {"name": "iOS/Android App Development", "platform": "Udemy", "skills_covered": "Flutter, Swift, App Developer"},
    {"name": "Data Science Specialization", "platform": "Coursera", "skills_covered": "Python, Statistics, Data Science"},
    {"name": "Machine Learning Mastery", "platform": "DeepLearning.AI", "skills_covered": "Deep Learning, PyTorch, AI/ML Engineer"},
    {"name": "Google Cybersecurity Certificate", "platform": "Coursera", "skills_covered": "Networking, Security, Cybersecurity"},
    {"name": "Bioinformatics Specialization", "platform": "Coursera", "skills_covered": "Biology, Python, Bioinformatics"},
    {"name": "Medical Device Engineering", "platform": "edX", "skills_covered": "Engineering, Biology, Biomedical"},
    {"name": "Genomics & Genetics Course", "platform": "FutureLearn", "skills_covered": "Genetics, DNA, Biology"},
    {"name": "Chartered Accountancy Prep", "platform": "ICAI", "skills_covered": "Accounting, Finance, Commerce"},
    {"name": "Financial Modeling & Valuation", "platform": "Wall Street Prep", "skills_covered": "Excel, Finance, Investment Banking"}
]

def seed():
    with app.app_context():
        # Clear existing data
        db.drop_all()
        db.create_all()
        
        for c in careers_data:
            career = Career(**c)
            db.session.add(career)
        
        for co in courses_data:
            course = Course(**co)
            db.session.add(course)
            
        db.session.commit()
        print("Database seeded successfully!")

if __name__ == '__main__':
    seed()
