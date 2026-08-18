from app import app, Career
from ml_model import get_recommendations

with app.app_context():
    careers = Career.query.all()
    user_profile = "PCB Biology"
    recs = get_recommendations(user_profile, careers)
    print("Recommendations for PCB Biology:")
    for r in recs:
        print(f"- {r['name']}: {r['match_score']}%")
