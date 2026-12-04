# src/dashboard/layout.py
import streamlit as st


def sidebar():
    """Create a professional sidebar with navigation and status"""
    
    st.sidebar.markdown("""
    <style>
        [data-testid="stSidebarNav"] {
            background: linear-gradient(180deg, #1a2849 0%, #0f172a 100%);
        }
    </style>
    """, unsafe_allow_html=True)
    
    st.sidebar.markdown("""
    <div style="background: linear-gradient(135deg, #0066cc 0%, #1e40af 100%); 
                color: white; padding: 1.5rem; border-radius: 8px; margin-bottom: 2rem;">
        <h3 style="margin: 0; font-size: 1.5rem;">🛡️ Security Hub</h3>
        <p style="margin: 0.5rem 0 0 0; opacity: 0.9; font-size: 0.9rem;">Real-time Threat Detection</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📊 Navigation")
    
    nav_items = {
        "Overview": "📈",
        "IDS": "🔍",
        "UEBA": "👥",
        "IoT Security": "📱",
        "Cloud Security": "☁️",
        "Incidents": "⚠️"
    }
    
    selected_module = st.sidebar.radio(
        "Select Module",
        list(nav_items.keys()),
        label_visibility="collapsed",
        format_func=lambda x: f"{nav_items[x]} {x}"
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### ⚙️ Configuration")
    
    with st.sidebar.expander("🔧 Advanced Settings"):
        col1, col2 = st.columns(2)
        with col1:
            st.checkbox("Auto Refresh", value=True)
        with col2:
            st.checkbox("Dark Mode", value=True)
        
        st.selectbox(
            "Refresh Rate",
            ["5 seconds", "30 seconds", "1 minute", "5 minutes"],
            index=1
        )
        
        st.slider("Alert Sensitivity", 0, 100, 75)
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📞 Support")
    
    st.sidebar.markdown("""
    <div style="background: #1e293b; border-left: 4px solid #0066cc; padding: 1rem; border-radius: 6px; color: #cbd5e1; font-size: 0.85rem;">
        <strong>Need Help?</strong><br>
        📧 support@security.com<br>
        📞 +1 (555) 000-0000<br>
        🔗 docs.security.com
    </div>
    """, unsafe_allow_html=True)
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("""
    <div style='text-align: center; color: #94a3b8; font-size: 0.8rem; margin-top: 2rem;'>
        <p style="margin: 0;">🔐 Security Analytics v1.0</p>
        <p style="margin: 0.25rem 0 0 0;">Powered by Advanced ML</p>
    </div>
    """, unsafe_allow_html=True)
    
    return selected_module


def create_header(title, subtitle=""):
    """Create a professional header section"""
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #0066cc 0%, #1e40af 100%); 
                color: white; padding: 2rem; border-radius: 10px; margin-bottom: 2rem;
                box-shadow: 0 10px 30px rgba(0, 102, 204, 0.3);">
        <h1 style="margin: 0; font-size: 2.5rem; font-weight: 700;">{title}</h1>
        {f'<p style="margin: 0.5rem 0 0 0; font-size: 1rem; opacity: 0.95;">{subtitle}</p>' if subtitle else ''}
    </div>
    """, unsafe_allow_html=True)


def create_metric_row(metrics_dict):
    """Create a professional metrics row"""
    cols = st.columns(len(metrics_dict))
    
    for col, (label, value) in zip(cols, metrics_dict.items()):
        with col:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #1e293b 0%, #334155 100%); 
                        border: 1px solid #475569; border-radius: 8px; padding: 1.5rem;
                        text-align: center; transition: all 0.3s ease;
                        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);">
                <div style="font-size: 0.9rem; color: #cbd5e1; text-transform: uppercase; 
                           letter-spacing: 0.5px; font-weight: 600; margin-bottom: 0.5rem;">
                    {label}
                </div>
                <div style="font-size: 2rem; font-weight: 700; color: #0066cc; margin: 0.5rem 0;">
                    {value}
                </div>
            </div>
            """, unsafe_allow_html=True)


def create_section_header(title):
    """Create a professional section header"""
    st.markdown(f"""
    <div style="margin: 2rem 0 1rem 0;">
        <h3 style="font-size: 1.5rem; font-weight: 700; color: #f1f5f9; margin: 0; display: flex; align-items: center; gap: 0.75rem;">
            {title}
        </h3>
    </div>
    """, unsafe_allow_html=True)


def create_info_box(title, content, style="info"):
    """Create a professional info box"""
    colors = {
        "info": {"border": "#0891b2", "bg": "rgba(8, 145, 178, 0.1)"},
        "success": {"border": "#16a34a", "bg": "rgba(22, 163, 74, 0.1)"},
        "warning": {"border": "#ea580c", "bg": "rgba(234, 88, 12, 0.1)"},
        "danger": {"border": "#dc2626", "bg": "rgba(220, 38, 38, 0.1)"}
    }
    
    color = colors.get(style, colors["info"])
    
    st.markdown(f"""
    <div style="background: linear-gradient(90deg, {color['bg']} 0%, rgba(255,255,255,0.02) 100%); 
                border-left: 4px solid {color['border']}; padding: 1rem; border-radius: 6px;
                color: #cbd5e1; margin: 1rem 0;">
        <strong>{title}</strong><br>
        <small>{content}</small>
    </div>
    """, unsafe_allow_html=True)
