import sqlite3
import hashlib
import os
import streamlit as st

DB_PATH = 'users.db'

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            email TEXT UNIQUE,
            password_hash TEXT
        )
    ''')
    conn.commit()
    conn.close()

def create_user(username, email, password):
    init_db()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        # Check empty fields
        if not username or not email or not password:
            return False, "All fields are required!"
            
        c.execute("INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
                  (username, email, hash_password(password)))
        conn.commit()
        return True, "Account created! Please login."
    except sqlite3.IntegrityError:
        return False, "Username or Email already exists."
    finally:
        conn.close()

def verify_user(username, password):
    init_db()
    if not username or not password:
        return False
        
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT password_hash FROM users WHERE username=? OR email=?", (username, username))
    result = c.fetchone()
    conn.close()
    
    if result and result[0] == hash_password(password):
        return True
    return False

def show_login_page():

    st.markdown("""
    <style>

    /* ---------- Global Background Override for Login ---------- */
    .stApp {
        background-color: #f4f6f9 !important;
        background-image: none !important;
    }

    /* ---------- Header ---------- */
    .login-header {
        text-align:center;
        margin-top:60px;
        margin-bottom:30px;
    }

    .login-header h1 {
        font-size: 2.8rem;
        font-weight: 700;
        color: #0b3b75;
        margin-bottom: 8px;
        font-family: 'Poppins', sans-serif;
    }

    .login-header p {
        font-size: 1.1rem;
        color: #6b7280;
    }

    /* ---------- Banking Login Card ---------- */
    .login-card-container {
        background: #ffffff;
        border-radius: 12px;
        border: 1px solid #e5e7eb;
        padding: 40px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
    }

    /* ---------- Tabs ---------- */
    .stTabs [data-baseweb="tab-list"] {
        justify-content: flex-start;
        border-bottom: 2px solid #f3f4f6;
        margin-bottom: 24px;
    }

    .stTabs [data-baseweb="tab"] {
        color: #6b7280 !important;
        font-weight: 500;
    }

    .stTabs [aria-selected="true"] {
        color: #0b3b75 !important;
        border-bottom: 2px solid #0b3b75 !important;
    }

    /* ---------- Overrides ---------- */
    label {
        color: #374151 !important;
        font-weight: 500 !important;
    }

    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        """
        <div class='login-header'>
        <h1>Intelli<span>Credit</span></h1>
        <p>AI-Powered Corporate Credit Decisioning Workspace</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns([1,1.4,1])

    with col2:
        tab1, tab2 = st.tabs(["Login","Sign Up"])

        with tab1:

            st.markdown("#### Welcome Back")

            username = st.text_input("Username / Email", placeholder="Enter your username or email", key="login_user")

            show_login_pass = st.checkbox("Show password", key="show_login_pass")

            password = st.text_input(
                "Password",
                type="default" if show_login_pass else "password",
                placeholder="Enter your password",
                key="login_pass"
            )

            if st.button("Login", use_container_width=True):

                if verify_user(username,password):
                    st.session_state['authenticated'] = True
                    st.session_state['username'] = username
                    st.rerun()
                else:
                    st.error("Incorrect username or password")

        with tab2:

            st.markdown("#### Create Account")

            new_username = st.text_input("Username", placeholder="e.g. jdoe_analyst", key="reg_user")
            new_email = st.text_input("Email", placeholder="name@corporate.com", key="reg_email")

            show_reg_pass = st.checkbox("Show password", key="show_reg_pass")

            new_password = st.text_input(
                "Password",
                type="default" if show_reg_pass else "password",
                placeholder="Create a secure password",
                key="reg_pass"
            )

            if st.button("Create Account", use_container_width=True):

                success,msg = create_user(new_username,new_email,new_password)

                if success:
                    st.success(msg)
                else:
                    st.error(msg)