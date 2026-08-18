import csv
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ─── Load the CSV dataset once at startup ────────────────────────────────────
DATASET_PATH = os.path.join(os.path.dirname(__file__), '..', 'archive',
                            'AI-based Career Recommendation System.csv')

_dataset = []   # list of dicts: {skills, interests, career, score}

def _load_dataset():
    global _dataset
    if _dataset:
        return _dataset
    try:
        with open(DATASET_PATH, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                _dataset.append({
                    'skills':    row['Skills'].replace(';', ', '),
                    'interests': row['Interests'].replace(';', ', '),
                    'career':    row['Recommended_Career'].strip(),
                    'score':     float(row['Recommendation_Score'])
                })
    except Exception as e:
        print(f"[ML] Warning: could not load dataset – {e}")
    return _dataset

# ─── Build unique career profiles from dataset ───────────────────────────────
def _build_career_profiles():
    """Aggregate all dataset rows by career, merging skills & interests."""
    dataset = _load_dataset()
    career_map = {}
    for row in dataset:
        c = row['career']
        if c not in career_map:
            career_map[c] = {'skills': set(), 'interests': set(), 'scores': []}
        career_map[c]['skills'].update([s.strip() for s in row['skills'].split(',')])
        career_map[c]['interests'].update([i.strip() for i in row['interests'].split(',')])
        career_map[c]['scores'].append(row['score'])

    profiles = []
    for career, data in career_map.items():
        avg_score = round(sum(data['scores']) / len(data['scores']), 2)
        profiles.append({
            'name':      career,
            'skills':    ', '.join(sorted(data['skills'])),
            'interests': ', '.join(sorted(data['interests'])),
            'avg_score': avg_score,
            'text':      f"{career} {' '.join(data['skills'])} {' '.join(data['interests'])}"
        })
    return profiles

# ─── Main recommendation function ────────────────────────────────────────────
def get_recommendations(user_profile, careers=None):
    """
    Returns top-3 career recommendations using TF-IDF cosine similarity
    against the real CSV dataset.

    `careers` (SQLAlchemy Career objects) are used as a fallback for
    salary / description / job_outlook / responsibilities.  Pass None
    to skip DB enrichment.
    """
    career_profiles = _build_career_profiles()
    if not career_profiles:
        return _fallback(careers, user_profile)

    # Build TF-IDF matrix
    texts = [cp['text'] for cp in career_profiles] + [user_profile]
    try:
        vectorizer = TfidfVectorizer(stop_words='english')
        matrix = vectorizer.fit_transform(texts)
    except Exception as e:
        print(f"[ML] TF-IDF error: {e}")
        return _fallback(careers, user_profile)

    # Cosine similarity: user (last row) vs all careers
    sim = cosine_similarity(matrix[-1], matrix[:-1])[0]

    # Sort descending, take top 3
    top_indices = sorted(range(len(sim)), key=lambda i: sim[i], reverse=True)[:3]

    # Build a lookup from Career DB objects (optional enrichment)
    db_lookup = {}
    if careers:
        for c in careers:
            db_lookup[c.name.lower()] = c

    results = []
    for idx in top_indices:
        cp = career_profiles[idx]
        match_pct = round(float(sim[idx]) * 100, 1)

        # Try to enrich from DB; fall back to dataset values
        db = db_lookup.get(cp['name'].lower())
        results.append({
            'name':            cp['name'],
            'match_score':     match_pct,
            'required_skills': cp['skills'],
            'description':     db.description if db else f"A career in {cp['name']} focusing on {cp['skills'][:80]}.",
            'salary':          db.salary if db else 'Competitive',
            'job_outlook':     db.job_outlook if db and hasattr(db, 'job_outlook') else 'High Demand',
            'responsibilities':db.responsibilities if db and hasattr(db, 'responsibilities') else
                               f"Work with {cp['skills'][:100]} to deliver impactful solutions."
        })

    return results


def _fallback(careers, user_profile):
    """Old DB-only fallback in case CSV fails to load."""
    if not careers:
        return []
    texts = [f"{c.name} {c.required_skills}" for c in careers] + [user_profile]
    try:
        vectorizer = TfidfVectorizer(stop_words='english')
        matrix = vectorizer.fit_transform(texts)
        sim = cosine_similarity(matrix[-1], matrix[:-1])[0]
        top = sorted(range(len(sim)), key=lambda i: sim[i], reverse=True)[:3]
        return [{
            'name': careers[i].name,
            'match_score': round(float(sim[i]) * 100, 1),
            'required_skills': careers[i].required_skills,
            'description': careers[i].description or '',
            'salary': careers[i].salary or 'Competitive',
            'job_outlook': getattr(careers[i], 'job_outlook', 'High Demand'),
            'responsibilities': getattr(careers[i], 'responsibilities', '')
        } for i in top]
    except Exception:
        return []
