import streamlit as st
import sqlite3
import bcrypt

# Database connection
conn = sqlite3.connect("users.db", check_same_thread=False)
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    username TEXT,
    password TEXT
)
""")
conn.commit()

st.title("🔐 Secure Login System")

menu = ["Login", "Register"]
choice = st.sidebar.selectbox("Menu", menu)

# Register
if choice == "Register":
    st.subheader("Create New Account")

    new_user = st.text_input("Username")
    new_password = st.text_input("Password", type="password")

    if st.button("Register"):
        hashed_password = bcrypt.hashpw(new_password.encode(), bcrypt.gensalt())

        cursor.execute("INSERT INTO users VALUES (?, ?)", 
                       (new_user, hashed_password))
        conn.commit()

        st.success("Account Created Successfully!")

# Login
elif choice == "Login":
    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        cursor.execute("SELECT * FROM users WHERE username=?", (username,))
        user = cursor.fetchone()

        if user:
            stored_password = user[1]

            if bcrypt.checkpw(password.encode(), stored_password):
                st.success(f"Welcome {username} 🎉")
                st.write("Login Successful")
            else:
                st.error("Incorrect Password")

        else:
            st.error("User Not Found")