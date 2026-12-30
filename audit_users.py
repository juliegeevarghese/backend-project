from bizowner_deadlines import create_app, db
from bizowner_deadlines.models import User  # adjust if User is in a different file

app = create_app("development")

with app.app_context():
    users = User.query.limit(3).all()
    for u in users:
        print(u.id, u.email, u.password_hash)