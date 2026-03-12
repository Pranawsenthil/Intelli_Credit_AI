import streamlit as st

def inject_custom_css():
    """Injects the custom CSS file into the Streamlit app."""
    try:
        with open("styles.css") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.error("styles.css not found.")

def render_hero_section():
    """Renders the banking-style hero banner section."""
    st.markdown("""
    <div class="hero-section">
        <div class="hero-content">
            <h1 class="hero-title">Smarter Corporate <br>Credit Analysis</h1>
            <p class="hero-subtitle">
                Analyze corporate financial documents using AI and generate structured credit appraisal reports with confidence.
            </p>
        </div>
        <div class="hero-image">
            <!-- Space for a professional illustration or icon if needed -->
            <div style="font-size: 8rem; color: #f1f3f7; opacity: 0.8;">🏦</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_custom_navbar(username="User"):
    """Renders the top branding for the banking navbar."""
    st.markdown(f"""
    <div class="custom-navbar">
        <div class="nav-logo">
            <h2>Intelli<span>Credit</span></h2>
        </div>
        <div class="nav-search">
            <input type="text" placeholder="Search accounts or documents...">
        </div>
        <div class="nav-profile" style="display: flex; align-items: center; gap: 10px;">
            <span style="color: white; font-weight: 500;">{username}</span>
            <div style="width: 32px; height: 32px; background: rgba(255,255,255,0.2); border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 0.8rem;">
                {username[0] if username else 'U'}
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
