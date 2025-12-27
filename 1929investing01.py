import plotly.graph_objects as go

# -----------------------------
# Data
# -----------------------------
activities = [
    "Margin Buying (Speculative Leverage)",
    "Panic Selling & Mass Liquidation",
    "Flight to Safety (Government Bonds)",
    "Short Selling (Bearish Bets)",
    "Government Investment (New Deal)"
]

impact_level = [5, 5, 3, 4, 4]

# -----------------------------
# Chart: Impact Comparison
# -----------------------------
fig = go.Figure()

fig.add_trace(go.Bar(
    y=activities,
    x=impact_level,
    orientation="h",
    text=impact_level,
    textposition="auto"
))

fig.update_layout(
    title="1929 Crash & Great Depression – Key Investing Activities",
    xaxis_title="Impact Intensity (1 = Low, 5 = Extreme)",
    yaxis_title="Investing Activity",
    xaxis=dict(range=[0, 5]),
    height=500
)

fig.show()
