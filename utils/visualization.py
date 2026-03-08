"""Visualization utilities for MedSafe AI Streamlit app."""

import plotly.graph_objects as go


def create_risk_gauge(score: str, score_num: int) -> go.Figure:
    """Create a semicircular gauge chart for emergency risk score."""
    color_map = {"LOW": "#00ff88", "MEDIUM": "#ffb800", "HIGH": "#ff4d6d"}
    bar_color = color_map.get(score, "#00d4ff")

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score_num,
        number={"suffix": "%", "font": {"size": 42, "color": bar_color}},
        title={"text": f"Risk Level: {score}", "font": {"size": 20, "color": "#f0f4ff"}},
        gauge={
            "axis": {"range": [0, 100], "tickcolor": "#4a5568", "tickfont": {"color": "#8896b3"}},
            "bar": {"color": bar_color, "thickness": 0.3},
            "bgcolor": "rgba(255,255,255,0.04)",
            "bordercolor": "rgba(255,255,255,0.09)",
            "steps": [
                {"range": [0, 40], "color": "rgba(0,255,136,0.1)"},
                {"range": [40, 70], "color": "rgba(255,184,0,0.1)"},
                {"range": [70, 100], "color": "rgba(255,77,109,0.1)"},
            ],
            "threshold": {
                "line": {"color": bar_color, "width": 4},
                "thickness": 0.8,
                "value": score_num,
            },
        },
    ))

    fig.update_layout(
        height=280,
        margin={"t": 60, "b": 20, "l": 40, "r": 40},
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"family": "Inter, sans-serif"},
    )
    return fig


def create_severity_chart(interactions: list[dict]) -> go.Figure:
    """Create a bar chart showing interaction severity distribution."""
    severity_counts = {"high": 0, "moderate": 0, "low": 0}
    for item in interactions:
        sev = item.get("severity", "low")
        severity_counts[sev] = severity_counts.get(sev, 0) + 1

    labels = ["High", "Moderate", "Low"]
    values = [severity_counts["high"], severity_counts["moderate"], severity_counts["low"]]
    colors = ["#ff4d6d", "#ffb800", "#00d4ff"]

    fig = go.Figure(go.Bar(
        x=labels,
        y=values,
        marker_color=colors,
        text=values,
        textposition="auto",
        textfont={"color": "#f0f4ff"},
    ))

    fig.update_layout(
        title={"text": "Interaction Severity Distribution", "font": {"color": "#f0f4ff", "size": 16}},
        height=260,
        margin={"t": 50, "b": 30, "l": 40, "r": 20},
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis={"color": "#8896b3", "gridcolor": "rgba(255,255,255,0.05)"},
        yaxis={"color": "#8896b3", "gridcolor": "rgba(255,255,255,0.05)", "dtick": 1},
        font={"family": "Inter, sans-serif"},
    )
    return fig
