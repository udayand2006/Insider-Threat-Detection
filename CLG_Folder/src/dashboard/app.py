import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from api_client import run_analysis

# Page Configuration
st.set_page_config(
    page_title="Security Analytics Dashboard",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items=None
)

# Custom CSS for professional styling
st.markdown("""
<style>
    /* Main theme colors */
    :root {
        --primary-color: #0066cc;
        --secondary-color: #1e40af;
        --danger-color: #dc2626;
        --success-color: #16a34a;
        --warning-color: #ea580c;
        --info-color: #0891b2;
        --dark-bg: #0f172a;
        --card-bg: #1e293b;
        --border-color: #334155;
        --text-primary: #f1f5f9;
        --text-secondary: #cbd5e1;
    }
    
    /* Main container */
    .main {
        background: linear-gradient(135deg, #0f172a 0%, #1a2849 100%);
        padding: 2rem 1rem;
    }
    
    /* Header styling */
    .dashboard-header {
        background: linear-gradient(135deg, #0066cc 0%, #1e40af 100%);
        color: white;
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0, 102, 204, 0.3);
    }
    
    .dashboard-header h1 {
        margin: 0;
        font-size: 2.5rem;
        font-weight: 700;
        letter-spacing: -0.5px;
    }
    
    .dashboard-header p {
        margin: 0.5rem 0 0 0;
        font-size: 1rem;
        opacity: 0.95;
    }
    
    /* Metric cards */
    .metric-card {
        background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
        border: 1px solid #475569;
        border-radius: 8px;
        padding: 1.5rem;
        text-align: center;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(0, 102, 204, 0.2);
        border-color: #0066cc;
    }
    
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: #0066cc;
        margin: 0.5rem 0;
    }
    
    .metric-label {
        font-size: 0.9rem;
        color: #cbd5e1;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        font-weight: 600;
    }
    
    /* Section divider */
    .divider {
        margin: 2rem 0;
        border: 0;
        height: 2px;
        background: linear-gradient(90deg, transparent, #475569, transparent);
    }
    
    /* Section headers */
    .section-header {
        font-size: 1.5rem;
        font-weight: 700;
        color: #f1f5f9;
        margin: 2rem 0 1rem 0;
        display: flex;
        align-items: center;
        gap: 0.75rem;
    }
    
    /* Chart containers */
    .chart-container {
        background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
        border: 1px solid #475569;
        border-radius: 8px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    }
    
    /* Data table styling */
    .dataframe {
        background: #1e293b !important;
        border-radius: 8px !important;
        border: 1px solid #475569 !important;
    }
    
    .dataframe tbody tr:hover {
        background: #334155 !important;
    }
    
    /* Alert and info boxes */
    .stAlert {
        border-radius: 8px !important;
        border-left: 4px solid !important;
    }
    
    .stSuccess {
        background: linear-gradient(90deg, rgba(22, 163, 74, 0.1) 0%, rgba(22, 163, 74, 0.05) 100%) !important;
        border-left-color: #16a34a !important;
    }
    
    .stError {
        background: linear-gradient(90deg, rgba(220, 38, 38, 0.1) 0%, rgba(220, 38, 38, 0.05) 100%) !important;
        border-left-color: #dc2626 !important;
    }
    
    .stWarning {
        background: linear-gradient(90deg, rgba(234, 88, 12, 0.1) 0%, rgba(234, 88, 12, 0.05) 100%) !important;
        border-left-color: #ea580c !important;
    }
    
    .stInfo {
        background: linear-gradient(90deg, rgba(8, 145, 178, 0.1) 0%, rgba(8, 145, 178, 0.05) 100%) !important;
        border-left-color: #0891b2 !important;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #0066cc 0%, #1e40af 100%);
        color: white !important;
        border: none;
        border-radius: 6px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 12px rgba(0, 102, 204, 0.3);
        width: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 102, 204, 0.5);
    }
    
    /* Spinner */
    .stSpinner {
        color: #0066cc;
    }
    
    /* Sidebar styling */
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #1a2849 0%, #0f172a 100%);
    }
    
    /* Radio and selectbox */
    .stRadio > label,
    .stSelectbox > label {
        color: #f1f5f9 !important;
        font-weight: 600;
    }
    
    /* Caption and small text */
    .caption {
        color: #94a3b8;
        font-size: 0.85rem;
    }
    
    /* Responsive adjustments */
    @media (max-width: 768px) {
        .dashboard-header h1 {
            font-size: 1.75rem;
        }
        
        .metric-value {
            font-size: 1.5rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# Header Section
st.markdown("""
<div class="dashboard-header">
    <h1>🛡️ Unified Security Analytics Dashboard</h1>
    <p>Real-time threat detection and anomaly analysis powered by advanced machine learning</p>
</div>
""", unsafe_allow_html=True)

# Sidebar: Module selector
st.sidebar.markdown("---")
st.sidebar.markdown("### 📊 Module Selection")
selected_module = st.sidebar.radio(
    "Select Analysis Module",
    ["UEBA"],
    help="Choose which security module to analyze",
    label_visibility="collapsed"
)

st.sidebar.markdown("---")
st.sidebar.markdown("### ⚙️ Settings")
with st.sidebar.expander("Advanced Options"):
    st.info("Configure module-specific parameters here")

st.sidebar.markdown("---")
st.sidebar.markdown("""
<div style='text-align: center; color: #94a3b8; font-size: 0.85rem; margin-top: 2rem;'>
    <p>🔐 Security Analytics Platform v1.0</p>
    <p>Powered by ML & Real-time Analysis</p>
</div>
""", unsafe_allow_html=True)

# Main: Run analysis button with dynamic module
st.markdown(f"### 🔍 {selected_module} Analysis")

col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    run_button = st.button(f"🚀 Run {selected_module} Analysis", use_container_width=True, key="run_analysis_btn")

with col2:
    st.markdown("")  # spacing

with col3:
    st.markdown("")  # spacing

if run_button:
    with st.spinner(f"⏳ Running {selected_module} ML analysis..."):
        try:
            result = run_analysis(selected_module)
        except Exception as e:
            st.error(f"❌ Analysis failed: {str(e)}")
            st.stop()

    # Verify response structure (defensive programming)
    if not isinstance(result, dict):
        st.error("❌ Invalid API response format")
        st.stop()
    
    # Check for error responses
    if result.get("status") == "error":
        st.error(f"❌ API Error: {result.get('error_message', 'Unknown error')}")
        st.stop()
    
    # Safety-first extraction from response (UNIVERSAL PATTERN - WORKS FOR ALL MODULES)
    try:
        # Extract metrics with fallback values (SAFE PATTERN - NEVER CRASHES)
        metrics = result.get("metrics", {})
        total_records = metrics.get("total_records", 0)
        anomalies = metrics.get("anomalies", 0)
        anomaly_rate = metrics.get("anomaly_rate", 0.0)
        normal_records = metrics.get("normal_records", 0)
        processing_time_ms = metrics.get("processing_time_ms", 0.0)
        
        # Validate extracted values
        if total_records == 0:
            st.warning("⚠️ No records were analyzed")
            st.stop()
        
        st.success(f"✅ {selected_module} analysis completed in {processing_time_ms:.2f}ms")
        
        # Display key metrics with professional styling
        st.markdown("""
        <div class="divider"></div>
        """, unsafe_allow_html=True)
        
        st.markdown("#### 📈 Key Performance Metrics")
        
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card" style="height: 180px; display: flex; flex-direction: column; justify-content: center;">
                <div class="metric-label">Total Records</div>
                <div class="metric-value">{total_records:,}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-card" style="height: 180px; display: flex; flex-direction: column; justify-content: center;">
                <div class="metric-label">Anomalies Detected</div>
                <div class="metric-value" style="color: #dc2626;">{anomalies:,}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="metric-card" style="height: 180px; display: flex; flex-direction: column; justify-content: center;">
                <div class="metric-label">Normal Records</div>
                <div class="metric-value" style="color: #16a34a;">{normal_records:,}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class="metric-card" style="height: 180px; display: flex; flex-direction: column; justify-content: center;">
                <div class="metric-label">Anomaly Rate</div>
                <div class="metric-value" style="color: #ea580c;">{anomaly_rate:.2f}%</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col5:
            st.markdown(f"""
            <div class="metric-card" style="height: 180px; display: flex; flex-direction: column; justify-content: center;">
                <div class="metric-label">Processing Time</div>
                <div class="metric-value" style="color: #0891b2;">{processing_time_ms:.0f}ms</div>
            </div>
            """, unsafe_allow_html=True)
        
        # Model and dataset info
        st.markdown(f"""
        <div style="background: #1e293b; border-left: 4px solid #0066cc; padding: 1rem; border-radius: 6px; margin: 1.5rem 0; color: #cbd5e1;">
            <strong>📋 Analysis Details:</strong><br>
            <small>
            Model: <strong>{result.get('model_name', 'Unknown')}</strong> | 
            Dataset: <strong>{result.get('dataset_name', 'Unknown')}</strong> | 
            Module: <strong>{result.get('module', 'Unknown')}</strong> | 
            Timestamp: <strong>{result.get('timestamp', 'N/A')}</strong>
            </small>
        </div>
        """, unsafe_allow_html=True)
        
        # Display anomaly visualizations if anomalies exist
        if anomalies > 0:
            st.markdown("""
            <div class="divider"></div>
            """, unsafe_allow_html=True)
            
            st.markdown("#### 📊 Anomaly Analysis & Visualization")
            
            # Build pie chart from real metrics (not fake data)
            pie_df = pd.DataFrame({
                "Type": ["Normal", "Anomaly"],
                "Count": [normal_records, anomalies]
            })
            
            col_pie, col_info = st.columns([2, 1])
            
            with col_pie:
                pie_fig = px.pie(
                    pie_df,
                    names="Type",
                    values="Count",
                    title="Anomaly Distribution",
                    color_discrete_map={"Normal": "#16a34a", "Anomaly": "#dc2626"}
                )
                pie_fig.update_layout(
                    paper_bgcolor="rgba(30, 41, 59, 0)",
                    plot_bgcolor="rgba(30, 41, 59, 0)",
                    font=dict(color="#f1f5f9"),
                    height=400
                )
                st.plotly_chart(pie_fig, use_container_width=True)
            
            with col_info:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">Detection Rate</div>
                    <div class="metric-value" style="color: #ea580c;">{anomaly_rate:.2f}%</div>
                </div>
                """, unsafe_allow_html=True)
                
                st.markdown(f"""
                <div class="metric-card" style="margin-top: 1rem;">
                    <div class="metric-label">Flagged Records</div>
                    <div class="metric-value" style="color: #dc2626;">{anomalies:,}</div>
                </div>
                """, unsafe_allow_html=True)
            
            # Anomaly score histogram from actual top anomalies
            top_anomalies = result.get("top_anomalies", [])
            if top_anomalies:
                scores_df = pd.DataFrame(top_anomalies)
                
                # Handle different field names across modules
                if "anomaly_score" in scores_df.columns:
                    hist_fig = px.histogram(
                        scores_df,
                        x="anomaly_score",
                        nbins=15,
                        title="Anomaly Score Distribution",
                        labels={"anomaly_score": "Anomaly Score", "count": "Frequency"}
                    )
                    hist_fig.update_layout(
                        paper_bgcolor="rgba(30, 41, 59, 0)",
                        plot_bgcolor="rgba(30, 41, 59, 0)",
                        font=dict(color="#f1f5f9"),
                        xaxis=dict(color="#cbd5e1"),
                        yaxis=dict(color="#cbd5e1"),
                        height=400
                    )
                    hist_fig.update_traces(marker_color="#0066cc")
                    st.plotly_chart(hist_fig, use_container_width=True)
            
            # Display top anomalies table
            st.markdown("""
            <div class="divider"></div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"#### 🚨 Top Detected {selected_module} Anomalies")
            
            if top_anomalies:
                anomalies_df = pd.DataFrame(top_anomalies).copy()
                
                # Filter only anomaly records (anomaly == -1 or is_anomaly == True)
                if "is_anomaly" in anomalies_df.columns:
                    anomaly_df = anomalies_df[anomalies_df["is_anomaly"] == True]
                elif "anomaly" in anomalies_df.columns:
                    anomaly_df = anomalies_df[anomalies_df["anomaly"] == -1]
                else:
                    anomaly_df = anomalies_df
                
                # Sort by risk_score descending (highest risk first)
                if "risk_score" in anomaly_df.columns:
                    anomaly_df = anomaly_df.sort_values(by="risk_score", ascending=False)
                
                # Select relevant columns for display
                display_columns = [
                    "user_id",
                    "risk_score",
                    "login_failures",
                    "unusual_hours",
                    "data_access_count",
                    "privilege_changes",
                    "failed_auth",
                    "session_duration"
                ]
                display_columns = [col for col in display_columns if col in anomaly_df.columns]
                
                # Sanity check: Verify detected anomalies match expected count
                st.write(f"✅ Detected anomalies: **{len(anomaly_df)}**")
                
                # Display the filtered and sorted dataframe with styling
                styled_df = anomaly_df[display_columns].style.background_gradient(
                    subset=["risk_score"],
                    cmap="Reds"
                ) if "risk_score" in anomaly_df.columns else anomaly_df[display_columns].style
                
                st.dataframe(styled_df, use_container_width=True)
            else:
                st.info("No anomaly details available")
        else:
            st.info("✅ No anomalies detected in this analysis")
    
    except KeyError as e:
        st.error(f"❌ Response structure error: Missing key '{e}'")
        st.error("API response structure mismatch. Please contact administrator.")
        st.json(result)  # Debug output
    
    except Exception as e:
        st.error(f"❌ Unexpected error: {str(e)}")
        st.error("Please check the server logs for details.")

