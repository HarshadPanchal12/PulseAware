import streamlit as st
import plotly.express as px
from api_clients import fetch_fda_data, fetch_elife_papers, fetch_healthcare_gov

st.set_page_config(page_title="PulseAware HealthTech", layout="wide", page_icon="🏥")

# --- CUSTOM CSS INJECTION ---
st.markdown("""
    <style>
    /* Main background */
    .stApp { background-color: #F8FAFC; }
    
    /* Custom Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #FFFFFF !important;
        border-right: 1px solid #E2E8F0;
    }
    
    /* Card-like containers for metrics */
    div[data-testid="stMetricValue"] {
        font-size: 32px;
        color: #1E293B;
        font-weight: 700;
    }
    
    /* Title styling */
    h1 { color: #0F172A; font-family: 'Inter', sans-serif; font-weight: 800; }
    
    /* Plotly chart container styling */
    .js-plotly-plot {
        border-radius: 12px;
        box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER SECTION ---
st.title("🛡️ PulseAware Health Dashboard")
st.markdown("##### Real-time Public Health Surveillance & Scientific Insights")

# Sidebar
st.sidebar.header("🔍 Controls")
query = st.sidebar.text_input("Enter Condition or Drug", "Aspirin")

if query:
    # Fetch all data
    fda_df = fetch_fda_data(query)
    papers = fetch_elife_papers(query)
    edu_content = fetch_healthcare_gov(query)

    # UI LAYOUT: Top Row Metrics
    m1, m2, m3 = st.columns(3)
    with m1:
        st.metric("FDA Reports (Total)", f"{fda_df['FDA Reports'].sum() if not fda_df.empty else 0:,}")
    with m2:
        st.metric("Research Volume", f"{len(papers)}+ Papers")
    with m3:
        st.metric("Safety Peak", fda_df['FDA Reports'].max() if not fda_df.empty else "N/A")

    st.divider()

    # Main Dashboard Body
    col_left, col_right = st.columns([2, 1])

    with col_left:
        st.subheader("📈 Safety & Surveillance Trend")
        if not fda_df.empty:
            fig = px.area(fda_df, x='Date', y='FDA Reports', color_discrete_sequence=['#3B82F6'])
            fig.update_layout(margin=dict(l=0, r=0, t=20, b=0), paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("No trend data found.")

    with col_right:
        st.subheader("📚 Top Research Links")
        for p in papers:
            st.markdown(f"**[{p['title']}]({p['url']})**")
            st.caption(f"Status: {p['type']}")
        
        st.divider()
        st.subheader("📝 Marketplace Awareness")
        if edu_content:
            for item in edu_content:
                with st.expander(item['title']):
                    st.write(item['content'].replace('<p>', '').replace('</p>', ''))
        else:
            st.info("No insurance-related resources found.")