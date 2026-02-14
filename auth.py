from database import Session, User, Attempt
import bcrypt

# ---------------- Register User ----------------
def register_user(username, password):
    session = Session()
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    new_user = User(
        username=username,
        password=hashed_password.decode('utf-8')
    )
    session.add(new_user)
    session.commit()
    session.close()

# ---------------- Login User ----------------
def login_user(username, password):
    session = Session()
    user = session.query(User).filter_by(username=username).first()

    if user and bcrypt.checkpw(password.encode('utf-8'), user.password.encode('utf-8')):
        # eagerly load attempts BEFORE closing session
        user.attempts = list(user.attempts)  # forces loading
        session.close()
        return user
    else:
        session.close()
        return None


# ---------------- Save Attempt ----------------
def save_attempt(user_id, scenario, score):
    session = Session()
    new_attempt = Attempt(
        scenario=scenario,
        score=score,
        user_id=user_id
    )
    session.add(new_attempt)
    session.commit()
    session.close()

# ---------------- Get User Stats ----------------
def get_user_stats(user_id):
    session = Session()
    attempts = session.query(Attempt).filter_by(user_id=user_id).all()
    session.close()
    if not attempts:
        return 0, 0  # total attempts, avg score
    total = len(attempts)
    avg = sum([a.score for a in attempts]) / total
    return total, round(avg, 2)

# ---------------- Get Leaderboard ----------------
def get_leaderboard():
    session = Session()
    users = session.query(User).all()
    leaderboard = []
    for user in users:
        attempts = user.attempts
        if attempts:
            max_score = max([a.score for a in attempts])
            leaderboard.append((user.username, max_score))
    session.close()
    leaderboard.sort(key=lambda x: x[1], reverse=True)
    return leaderboard[:5]  # Top 5
