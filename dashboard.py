import streamlit as st
from ui_components import render_hero_section

def render_dashboard():
    # Hero Section
    render_hero_section()
    
    # Action Buttons under Hero
    colA, colB, colEmpty = st.columns([1, 1, 4])
    with colA:
        if st.button("Analyze Company", use_container_width=True, key="btn_analyze_home"):
            st.session_state['active_tab'] = "Credit Analysis"
            st.rerun()
    with colB:
        if st.button("Upload Financial Documents", use_container_width=True, key="btn_upload_home"):
            st.session_state['active_tab'] = "Upload Documents"
            st.rerun()
        
    st.markdown("<br>", unsafe_allow_html=True)

    # Feature Shortcut Row
    st.markdown("### Quick Actions")
    sc1, sc2, sc3, sc4, sc5, sc6 = st.columns(6)
    
    shortcuts = [
        ("📁", "Upload", "Documents", "Upload Documents"),
        ("⚡", "Run", "Analysis", "Credit Analysis"),
        ("📊", "Risk", "Dashboard", "Credit Analysis"),
        ("💡", "Financial", "Insights", "Credit Analysis"),
        ("📄", "Generate", "CAM Report", "CAM Reports"),
        ("🎧", "Support", "Center", "Support")
    ]
    
    cols = [sc1, sc2, sc3, sc4, sc5, sc6]
    for i, (icon, t1, t2, tab) in enumerate(shortcuts):
        with cols[i]:
            if st.button(f"{icon}\n{t1} {t2}", key=f"sc_{i}", use_container_width=True):
                st.session_state['active_tab'] = tab
                st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # Statistics & Insights
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <p style="color: #6b7280; font-size: 0.9em; margin-bottom: 8px; text-transform: uppercase; font-weight: 600;">Total Applications</p>
        <h2 style="color: #0b3b75; font-size: 2.5rem; margin: 0; font-weight: 700;">1,284</h2>
        <p style="color: #10b981; font-size: 0.85em; margin-top: 8px;">↑ 12% from last month</p>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <p style="color: #6b7280; font-size: 0.9em; margin-bottom: 8px; text-transform: uppercase; font-weight: 600;">Approval Rate</p>
        <h2 style="color: #2aa7a1; font-size: 2.5rem; margin: 0; font-weight: 700;">76%</h2>
        <p style="color: #6b7280; font-size: 0.85em; margin-top: 8px;">Within target range</p>
        """, unsafe_allow_html=True)
        
    with col3:
        st.markdown("""
        <p style="color: #6b7280; font-size: 0.9em; margin-bottom: 8px; text-transform: uppercase; font-weight: 600;">Pending Reviews</p>
        <h2 style="color: #f59e0b; font-size: 2.5rem; margin: 0; font-weight: 700;">42</h2>
        <p style="color: #ef4444; font-size: 0.85em; margin-top: 8px;">Action required for 12</p>
        """, unsafe_allow_html=True)
    
    st.markdown("""
    <h3>Recent Credit Decisions</h3>
    <table>
        <thead>
            <tr>
                <th>Company Name</th>
                <th>Risk Status</th>
                <th>Analysis Date</th>
                <th>Analyst</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Stark Industries</strong></td>
                <td><span style="color: #10b981; font-weight: 500;">Approved</span></td>
                <td>Oct 24, 2023</td>
                <td>S. Rogers</td>
            </tr>
            <tr>
                <td><strong>Wayne Enterprises</strong></td>
                <td><span style="color: #f59e0b; font-weight: 500;">Moderate Risk</span></td>
                <td>Oct 23, 2023</td>
                <td>B. Wayne</td>
            </tr>
            <tr>
                <td><strong>Oscorp</strong></td>
                <td><span style="color: #ef4444; font-weight: 500;">Rejected</span></td>
                <td>Oct 21, 2023</td>
                <td>N. Osborn</td>
            </tr>
        </tbody>
    </table>
    """, unsafe_allow_html=True)
