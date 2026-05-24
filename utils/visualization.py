import plotly.graph_objects as go

def create_risk_gauge(confidence, category):
    colors = {"Low Risk": "green", "Medium Risk": "orange", "High Risk": "red"}
    fig = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = confidence,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Overall Disease Risk %"},
        gauge = {
            'axis': {'range': [None, 100]},
            'bar': {'color': colors.get(category, "blue")},
            'steps': [
                {'range': [0, 30], 'color': "lightgreen"},
                {'range': [30, 70], 'color': "lightyellow"},
                {'range': [70, 100], 'color': "lightcoral"}
            ]
        }
    ))
    return fig