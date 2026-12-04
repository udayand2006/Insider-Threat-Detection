import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# Professional color schemes
COLOR_PALETTE = {
    "primary": "#0066cc",
    "secondary": "#1e40af",
    "danger": "#dc2626",
    "success": "#16a34a",
    "warning": "#ea580c",
    "info": "#0891b2",
    "dark_bg": "#0f172a",
    "card_bg": "#1e293b",
    "border": "#475569",
    "text_primary": "#f1f5f9",
    "text_secondary": "#cbd5e1"
}

def apply_professional_theme(fig):
    """Apply professional theme to any plotly figure"""
    fig.update_layout(
        paper_bgcolor="rgba(30, 41, 59, 0)",
        plot_bgcolor="rgba(30, 41, 59, 0)",
        font=dict(
            family="'Segoe UI', 'Helvetica Neue', sans-serif",
            size=12,
            color=COLOR_PALETTE["text_primary"]
        ),
        xaxis=dict(
            color=COLOR_PALETTE["text_secondary"],
            gridcolor="#334155",
            showgrid=True,
            zeroline=False
        ),
        yaxis=dict(
            color=COLOR_PALETTE["text_secondary"],
            gridcolor="#334155",
            showgrid=True,
            zeroline=False
        ),
        title_font=dict(size=16, color=COLOR_PALETTE["text_primary"]),
        showlegend=True,
        legend=dict(
            bgcolor="rgba(30, 41, 59, 0.8)",
            bordercolor=COLOR_PALETTE["border"],
            borderwidth=1,
            font=dict(color=COLOR_PALETTE["text_primary"])
        ),
        hovermode="closest",
        margin=dict(l=50, r=50, t=80, b=50)
    )
    return fig


def anomaly_pie(result):
    """
    Create anomaly distribution pie chart with professional styling.
    Safely extracts metrics from new API response structure.
    """
    try:
        metrics = result.get("metrics", {})
        total_records = metrics.get("total_records", 0)
        anomalies = metrics.get("anomalies", 0)
        normal_records = metrics.get("normal_records", 0)
        
        # Fallback calculation if normal_records not provided
        if normal_records == 0:
            normal_records = total_records - anomalies
        
        fig = px.pie(
            names=["Normal", "Anomalies"],
            values=[normal_records, anomalies],
            title="Anomaly Distribution",
            color_discrete_map={
                "Normal": COLOR_PALETTE["success"],
                "Anomalies": COLOR_PALETTE["danger"]
            }
        )
        
        fig.update_traces(
            textposition="inside",
            textinfo="label+percent",
            textfont=dict(size=13, color="white")
        )
        
        fig = apply_professional_theme(fig)
        fig.update_layout(height=400)
        
        return fig
    except Exception as e:
        # Return error visualization
        return go.Figure().add_annotation(
            text=f"Error rendering pie chart: {str(e)}",
            showarrow=False
        )


def anomaly_score_hist(result):
    """
    Create anomaly score distribution histogram with professional styling.
    Safely handles top_anomalies from new API response.
    """
    try:
        top_anomalies = result.get("top_anomalies", [])
        
        if not top_anomalies:
            return go.Figure().add_annotation(
                text="No anomalies to display",
                showarrow=False
            )
        
        df = pd.DataFrame(top_anomalies)
        
        fig = px.histogram(
            df,
            x="anomaly_score",
            nbins=20,
            title="Anomaly Score Distribution",
            labels={"anomaly_score": "Anomaly Score", "count": "Frequency"}
        )
        
        fig.update_traces(marker_color=COLOR_PALETTE["primary"])
        
        fig = apply_professional_theme(fig)
        fig.update_layout(height=400)
        
        return fig
    except Exception as e:
        return go.Figure().add_annotation(
            text=f"Error rendering histogram: {str(e)}",
            showarrow=False
        )
