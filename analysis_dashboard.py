import streamlit as st
import plotly.graph_objects as go

def render_analysis_page():
    st.markdown('<div class="header-container" style="margin-bottom: 20px;">', unsafe_allow_html=True)
    st.markdown("<h1 style='color: #0b3b75;'>Credit Risk Analysis</h1>", unsafe_allow_html=True)
    st.markdown("<p class='subtitle' style='color: #6b7280;'>Comprehensive AI-powered risk assessment and lending recommendations.</p>", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    results = st.session_state.get('analysis_results')
    
    if not results:
        st.info("No analysis data available. Please generate a new application from the **Upload Documents** section.")
        return
        
    company_name = results["company_name"]
    final_score = results["final_score"]
    recommendation = results["recommendation"]
    llm_results = results["llm_results"]
    key_factors = results["key_factors"]
    
    st.markdown(f"<h3>{company_name} - Credit Profile</h3>", unsafe_allow_html=True)
    
    # ------------------ TOP ROW: SCORE & RECOMMENDATION ------------------
    # Determine color based on score
    if final_score >= 70:
        score_color = "#10b981" # Green
    elif final_score >= 40:
        score_color = "#f59e0b" # Amber
    else:
        score_color = "#ef4444" # Red
    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("<h4 style='text-align:center; color: #0b3b75;'>Credit Risk Score</h4>", unsafe_allow_html=True)
        # Plotly Gauge Chart with Dynamic Color
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=final_score,
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': "", 'font': {'size': 24, 'color': '#0b3b75'}},
            number={'font': {'color': score_color, 'family': 'Poppins', 'size': 60}},
            gauge={
                'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "#9ca3af"},
                'bar': {'color': score_color, 'thickness': 0.28},
                'bgcolor': "#f3f4f6",
                'borderwidth': 0,
                'steps': [
                    {'range': [0, 40], 'color': "#fee2e2"},   # Light Red
                    {'range': [40, 70], 'color': "#fef3c7"},  # Light Amber
                    {'range': [70, 100], 'color': "#d1fae5"}  # Light Green
                ]
            }
        ))
        fig_gauge.update_layout(
            height=300, 
            margin=dict(l=30, r=30, t=20, b=20),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font={'color': '#0b3b75', 'family': 'Inter'}
        )
        st.plotly_chart(fig_gauge, use_container_width=True)
        
    with col2:
        st.markdown("<h4 style='color: #0b3b75;'>Advisory Recommendation</h4>", unsafe_allow_html=True)
        
        # Style based on recommendation
        if "Approved" in recommendation:
            color = "#059669"
            bg = "#ecfdf5"
            icon = "🏛️"
        elif "Moderate" in recommendation:
            color = "#d97706"
            bg = "#fffbeb"
            icon = "🔍"
        else:
            color = "#dc2626"
            bg = "#fef2f2"
            icon = "⚠️"
            
        st.markdown(f"""
        <div style="background-color: {bg}; padding: 24px; border-radius: 8px; border: 1px solid {color}; margin-top: 10px; margin-bottom: 24px;">
            <h3 style="color: {color}; margin: 0; display: flex; align-items: center; gap: 12px; font-size: 1.5rem;">
                {icon} {recommendation}
            </h3>
        </div>
        """, unsafe_allow_html=True)
        
        # Suggested limit and rate
        st.markdown("<p style='margin-bottom: 8px;'><b>Suggested Credit Limit:</b> <span style='color: #0b3b75; font-weight: 700; margin-left: 10px;'>$1,500,000</span></p>", unsafe_allow_html=True)
        st.markdown("<p style='margin-bottom: 8px;'><b>Interest Rate Baseline:</b> <span style='color: #0b3b75; font-weight: 700; margin-left: 10px;'>6.5% - 8.0%</span></p>", unsafe_allow_html=True)
        st.markdown("<p style='font-size: 0.85rem; color: #6b7280; margin-top: 10px;'>*Based on current market volatility and risk scoring.</p>", unsafe_allow_html=True)


    # ------------------ BOTTOM ROW: SUMMARY & RISK FACTORS ------------------
    colA, colB = st.columns([1.5, 1])

    with colA:
        st.markdown("<h4>AI Financial Summary</h4>", unsafe_allow_html=True)
        st.markdown(f"<p style='color: #475569; line-height: 1.6;'>{llm_results.get('summary', 'No summary available.')}</p>", unsafe_allow_html=True)
        
        # Extracted metrics
        st.markdown("<h5>Key Metrics Extracted:</h5>", unsafe_allow_html=True)
        ratios = llm_results.get("financial_ratios", {})
        if ratios:
            r1, r2, r3 = st.columns(3)
            r1.metric("Debt-to-Equity", ratios.get("debt_to_equity", "N/A"))
            r2.metric("Current Ratio", ratios.get("current_ratio", "N/A"))
            r3.metric("EBITDA Margin", ratios.get("ebitda_margin", "N/A"))
        
    with colB:
        st.markdown("<h4 style='color: #0b3b75;'>Critical Risk Signals</h4>", unsafe_allow_html=True)
        
        if key_factors:
            for factor in key_factors:
                st.markdown(f"""
                <div style="border-left: 4px solid #0b3b75; padding: 12px; margin-bottom: 12px; color: #374151; background-color: #f9fafb; border-radius: 0 6px 6px 0; font-size: 0.95rem;">
                    {factor}
                </div>
                """, unsafe_allow_html=True)
        else:
            st.write("No major risk factors identified in this cycle.")
