from app import app, User
with app.app_context():
    users = User.query.all()
    for u in users:
        print(f"ID: {u.id}, Name: {u.name}, Edu: {u.education}, Skills: '{u.skills}', Interests: '{u.interests}'")
