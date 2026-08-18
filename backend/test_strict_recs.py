from app import app, Career
from ml_model import get_recommendations

with app.app_context():
    careers = Career.query.all()
    
    print("--- Recommendations for CS student ---")
    recs_cs = get_recommendations("CS Python Data Analysis", careers, "CS")
    for r in recs_cs:
        print(f"- {r['name']}")
        
    print("\n--- Recommendations for PCB student ---")
    recs_pcb = get_recommendations("PCB Python Data Analysis", careers, "PCB")
    for r in recs_pcb:
        print(f"- {r['name']}")
