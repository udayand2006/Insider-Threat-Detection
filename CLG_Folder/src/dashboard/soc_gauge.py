import plotly.graph_objects as go

def soc_gauge(value: int, title: str):
    return go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title={"text": title},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "black"},
            "steps": [
                {"range": [0, 25], "color": "#2ECC71"},
                {"range": [25, 50], "color": "#F1C40F"},
                {"range": [50, 75], "color": "#E67E22"},
                {"range": [75, 100], "color": "#E74C3C"},
            ],
            "threshold": {
                "line": {"color": "red", "width": 4},
                "thickness": 0.75,
                "value": value
            }
        }
    ))
