import streamlit as st
from auth import register_user, login_user, save_attempt, get_user_stats, get_leaderboard
from database import User, Session
import pandas as pd
import matplotlib.pyplot as plt

st.title("🎤 Speak Smart App")

# ---------------- Sidebar Menu ----------------
menu = st.sidebar.selectbox("Menu", ["Register", "Login"])

# ---------------- Register ----------------
if menu == "Register":
    st.subheader("Register New User")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Register"):
        register_user(username, password)
        st.success("User Registered Successfully!")

# ---------------- Login ----------------
elif menu == "Login":
    st.subheader("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = login_user(username, password)
        if user:
            st.success(f"Welcome {user.username}!")

            # ---------------- Submit Attempt ----------------
            st.subheader("Submit Your Attempt")
            scenario = st.text_input("Enter Scenario")
            score = st.slider("Score", 0, 100)

            if st.button("Submit Attempt"):
                save_attempt(user.id, scenario, score)
                st.success("Attempt Saved!")

            # ---------------- User Dashboard ----------------
            st.subheader("Your Dashboard")
            total, avg = get_user_stats(user.id)
            st.write(f"Total Attempts: {total}")
            st.write(f"Average Score: {avg}")

            # ---------------- User Attempts Chart ----------------
            st.subheader("Your Progress Chart")

            # ---------------- FIX DetachedInstanceError ----------------
            session = Session()
            user_with_session = session.query(User).filter_by(id=user.id).first()
            session_attempts = [a.score for a in user_with_session.attempts]
            session.close()

            if session_attempts:
                plt.figure(figsize=(6,4))
                plt.plot(range(1, len(session_attempts)+1), session_attempts, marker='o')
                plt.title("Your Scores Over Attempts")
                plt.xlabel("Attempt")
                plt.ylabel("Score")
                plt.grid(True)
                st.pyplot(plt)

            # ---------------- Leaderboard ----------------
            st.subheader("🏆 Leaderboard (Top 5)")
            leaderboard = get_leaderboard()
            df = pd.DataFrame(leaderboard, columns=["Username", "Max Score"])
            st.table(df)

        else:
            st.error("Invalid Credentials")

