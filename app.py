import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import time
import os
from aether.intelligence import AetherIntelligence

# =============================================================================
# AETHER AI: PLANETARY OPERATING SYSTEM - TERMINAL V6
# =============================================================================

st.set_page_config(page_title="Aether AI | Planetary Command", page_icon="💠", layout="wide")

# Load Design System
if os.path.exists('aether/assets/master.css'):
    with open('aether/assets/master.css') as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

@st.cache_resource
def boot_system():
    ai = AetherIntelligence()
    data_bundle = ai.load_synchronized_data()
    ai.train_predictive_core(data_bundle['world'])
    return ai, data_bundle

engine, data = boot_system()

# -----------------------------------------------------------------------------
# SIDEBAR NAVIGATION
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("""<div style="padding:10px 0;"><h1 class="accent-text">AETHER <span style="font-weight:100; opacity:0.5;">AI</span></h1></div>""", unsafe_allow_html=True)
    module = st.radio("INTELLIGENCE MODULE", ["🛸 Planetary Scan", "🧠 Policy Workbench", "📂 Data Forensic"])
    st.markdown("---")
    st.markdown("### SYSTEM HUD")
    st.success("DATA SOURCE: REAL-TIME OWID")
    st.info(f"SYNC YEAR: {data['latest_year']}")

# -----------------------------------------------------------------------------
# MODULE 1: PLANETARY SCAN (Enhanced Interaction)
# -----------------------------------------------------------------------------
if module == "🛸 Planetary Scan":
    st.markdown("<h1>Planetary <span class='accent-text'>Scan</span></h1>", unsafe_allow_html=True)
    
    col_map, col_prof = st.columns([2, 1])
    
    with col_map:
        scrub_year = st.slider("Historical Time-Scrub", 1880, data['latest_year'], data['latest_year'])
        year_data = data['countries'][data['countries']['year'] == scrub_year]
        
        # Using ISO-3 for stability as Plotly recommends
        fig_map = px.choropleth(
            year_data, locations="iso_code",
            color="temperature_change_from_co2", hover_name="country",
            color_continuous_scale="RdBu_r", title=f"Planetary Thermal Matrix: {scrub_year}"
        )
        fig_map.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", margin=dict(l=0, r=0, t=0, b=0))
        st.plotly_chart(fig_map, width='stretch')

    with col_prof:
        st.markdown("### 🧬 Forensic <span class='accent-text'>Audit</span>", unsafe_allow_html=True)
        target_country = st.selectbox("Select Regional Target", sorted(data['countries']['country'].unique()))
        
        # Actionable Forensic Report
        with st.container():
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            report = engine.generate_forensic_report(data['countries'], target_country)
            st.markdown(report)
            st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# MODULE 2: POLICY WORKBENCH (High-Interaction HUD)
# -----------------------------------------------------------------------------
elif module == "🧠 Policy Workbench":
    st.markdown("<h1>Policy <span class='accent-text'>Workbench</span></h1>", unsafe_allow_html=True)
    
    c1, c2 = st.columns([1, 2])
    
    with c1:
        st.markdown("#### Simulation Calibration")
        reduction_rate = st.slider("Global CO2 Mitigation (%)", -2.0, 15.0, 2.5, step=0.5)
        mitigation_val = 1.0 - (reduction_rate / 100.0)
        
        # Calculate Breach Precisely
        breach_yr = engine.calculate_breach_date(data['world'], mitigation_val)
        
        st.markdown(f"""
            <div class="glass-card" style="text-align:center; border-color:#ff2d55;">
                <p class="readout-label" style="color:#ff2d55;">Predictive Breach Alert (1.5°C)</p>
                <div class="readout-value" style="font-size:3rem; color:#ff2d55;">{breach_yr if breach_yr < 2200 else 'AVOIDED'}</div>
                <p style="opacity:0.6; font-size:0.7rem;">CALCULATED MISSION HORIZON</p>
            </div>
        """, unsafe_allow_html=True)
        
    with c2:
        last = data['world'].iloc[-1]
        sim = engine.simulate_mitigation(int(last['year']), last['co2'], target_year=2100, mitigation_factor=mitigation_val)
        
        fig_sim = go.Figure()
        fig_sim.add_trace(go.Scatter(x=sim['year'], y=sim['temp'], name="Neural Path", line=dict(color='#00f2ff', width=3)))
        fig_sim.add_hline(y=1.5, line_color="#ff2d55", line_dash="dot", annotation_text="CRITICAL 1.5C")
        
        fig_sim.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", 
                            title=f"Atmospheric Recovery Trajectory ({reduction_rate}% Mitigation)")
        st.plotly_chart(fig_sim, width='stretch')

# -----------------------------------------------------------------------------
# MODULE 3: DATA FORENSIC (Fixed Crash and Real Data Verification)
# -----------------------------------------------------------------------------
elif module == "📂 Data Forensic":
    st.markdown("<h1>Data <span class='accent-text'>Forensic Audit</span></h1>", unsafe_allow_html=True)
    
    tab_audit, tab_corr = st.tabs(["Raw Ingress Audit", "Multi-Variable Matrix"])
    
    with tab_audit:
        st.info("Direct head of the 14MB Our World in Data (OWID) climate database (Raw CSV).")
        st.dataframe(data['raw_head'], width='stretch')
    
    with tab_corr:
        # FIXED: Cleaning NaNs for Size and Position to prevent plotly crash
        plot_df = data['countries'][data['countries']['year'] == data['latest_year']].copy()
        plot_df = plot_df.dropna(subset=['gdp', 'co2', 'population', 'temperature_change_from_co2'])
        
        fig_corr = px.scatter(
            plot_df, x='gdp', y='co2', size='population', color='temperature_change_from_co2',
            hover_name='country', log_x=True, log_y=True,
            title="Planetary Correlation Intelligence: GDP vs CO2 vs Impact",
            color_continuous_scale="RdBu_r"
        )
        fig_corr.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig_corr, width='stretch')

st.markdown("""<div style="margin-top:50px; opacity:0.2; text-align:center; font-size:0.6rem; letter-spacing:5px;">AETHER PLANETARY OS // VERSION 6.0 // TERMINAL STATE STABLE</div>""", unsafe_allow_html=True)
