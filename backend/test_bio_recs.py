from app import app, Career
from ml_model import get_recommendations

with app.app_context():
    careers = Career.query.all()
    
    print("--- Recommendations for Bio-Maths ---")
    recs_maths = get_recommendations("Biology Maths Statistics", careers)
    for r in recs_maths:
        print(f"- {r['name']}: {r['match_score']}%")
        
    print("\n--- Recommendations for Pure Biology (PCB) ---")
    recs_bio = get_recommendations("Biology Genetics Lab Research", careers)
    for r in recs_bio:
        print(f"- {r['name']}: {r['match_score']}%")
