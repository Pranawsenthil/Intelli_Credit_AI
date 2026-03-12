import streamlit as st
import os

def render_cam_reports():
    st.markdown('<div class="header-container" style="margin-bottom: 20px;">', unsafe_allow_html=True)
    st.markdown("<h1 style='color: #0b3b75;'>Credit Appraisal Memos (CAM)</h1>", unsafe_allow_html=True)
    st.markdown("<p class='subtitle' style='color: #6b7280;'>Official credit documentation and export center.</p>", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    results = st.session_state.get('analysis_results')
    
    if not results:
        st.info("No CAM reports available yet. Please complete a credit application via **Upload Documents**.")
        return
        
    company_name = results["company_name"]
    final_score = results["final_score"]
    recommendation = results["recommendation"]
    cam_filepath = results.get("cam_filepath")
    cam_filename = results.get("cam_filename")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f"<h3 style='color: #0b3b75;'>Draft CAM Preview: {company_name}</h3>", unsafe_allow_html=True)
        st.markdown("<hr style='border-color: #f3f4f6;'>", unsafe_allow_html=True)
        
        c1, c2 = st.columns(2)
        c1.markdown(f"**Subject:** {company_name}")
        c1.markdown(f"**Risk Score:** {final_score}/100")
        c2.markdown(f"**Recommendation:** {recommendation}")
        c2.markdown(f"**Status:** <span style='color: #10b981;'>Ready for Export</span>", unsafe_allow_html=True)
        
        st.markdown("<br><h4 style='color: #0b3b75;'>Executive Summary</h4>", unsafe_allow_html=True)
        st.write(results["llm_results"].get("summary", "No summary provided."))
        
        st.markdown("<br><h4 style='color: #0b3b75;'>Key Risk Factors</h4>", unsafe_allow_html=True)
        for factor in results.get("key_factors", []):
            st.markdown(f"• {factor}")
            
        st.markdown("<br><h4 style='color: #0b3b75;'>Market Intelligence Signals</h4>", unsafe_allow_html=True)
        for news in results.get("news_headlines", []):
            st.markdown(f"• {news}")
            
        
    with col2:
        st.markdown("<h3 style='color: #0b3b75;'>Export Center</h3>", unsafe_allow_html=True)
        st.markdown("<p style='color: #64748b; font-size: 0.9rem;'>Generate the formal Credit Appraisal Memo for credit committee review.</p>", unsafe_allow_html=True)
        
        if cam_filepath and os.path.exists(cam_filepath):
            with open(cam_filepath, "rb") as f:
                pdf_bytes = f.read()
                
            st.markdown("<br>", unsafe_allow_html=True)
            st.download_button(
                label="📥 Download Official CAM PDF",
                data=pdf_bytes,
                file_name=cam_filename,
                mime="application/pdf",
                use_container_width=True
            )
            st.markdown("<p style='font-size: 0.75rem; color: #9ca3af; margin-top: 10px;'>Format: ISO-27001 Compliant PDF</p>", unsafe_allow_html=True)
        else:
            st.error("Document generation error. Please re-run analysis.")
            
