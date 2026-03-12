import streamlit as st
import os
from streamlit_option_menu import option_menu

# Import routing modules
import auth
import dashboard
import upload_section
import analysis_dashboard
import cam_reports
import ui_components

# Initialize session state for auth and data
if 'authenticated' not in st.session_state:
    st.session_state['authenticated'] = False
if 'username' not in st.session_state:
    st.session_state['username'] = None
if 'analysis_results' not in st.session_state:
    st.session_state['analysis_results'] = None
if 'active_tab' not in st.session_state:
    st.session_state['active_tab'] = "Dashboard"

st.set_page_config(page_title="Intelli Credit", page_icon="🏦", layout="wide")

# Inject Global Premium Dark CSS
ui_components.inject_custom_css()

# Application Logic
if not st.session_state['authenticated']:
    # Render login page if not authenticated
    auth.show_login_page()
else:
    # Authenticated Layout - Top Navigation Bar
    ui_components.render_custom_navbar(username=st.session_state.get('username', 'User'))
    
    # Map tab names to indices
    nav_options = ["Dashboard", "Upload Documents", "Credit Analysis", "CAM Reports", "Support", "Logout"]
    try:
        default_index = nav_options.index(st.session_state.get('active_tab', "Dashboard"))
    except ValueError:
        default_index = 0

    selected_page = option_menu(
        menu_title=None,
        options=nav_options,
        icons=["house", "cloud-upload", "bar-chart-line", "file-earmark-text", "question-circle", "box-arrow-right"],
        menu_icon="cast",
        default_index=default_index,
        orientation="horizontal",
        styles={
            "container": {"padding": "0!important", "background-color": "white", "margin-top": "0px", "margin-bottom": "30px", "border-bottom": "1px solid #e5e7eb", "border-radius": "0"},
            "icon": {"color": "#6b7280", "font-size": "14px"}, 
            "nav-link": {"font-size": "14px", "text-align": "center", "margin":"0px", "--hover-color": "#f3f4f6", "color": "#4b5563", "padding": "10px 20px"},
            "nav-link-selected": {"background-color": "transparent", "color": "#0b3b75", "font-weight": "600", "border-bottom": "2px solid #0b3b75", "border-radius":"0"},
        }
    )
    
    # Sync state if user clicked manually
    if selected_page != st.session_state['active_tab']:
        st.session_state['active_tab'] = selected_page

    # Route navigation
    if selected_page == "Dashboard":
        dashboard.render_dashboard()
        
    elif selected_page == "Upload Documents":
        upload_section.render_upload_section()
        
    elif selected_page == "Credit Analysis":
        analysis_dashboard.render_analysis_page()
        
    elif selected_page == "CAM Reports":
        cam_reports.render_cam_reports()

    elif selected_page == "Support":
        st.title("Customer Support")
        st.info("Banking support services are currently being upgraded. Please contact your account manager for immediate assistance.")
        
    elif selected_page == "Logout":
        st.session_state['authenticated'] = False
        st.session_state['username'] = None
        st.rerun()
