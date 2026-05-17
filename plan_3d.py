import plotly.graph_objects as go

def generate_3d_plan(bedroom, hall, kitchen):
    rooms = ['Bedroom', 'Hall', 'Kitchen']
    heights = [bedroom, hall, kitchen]

    fig = go.Figure()

    fig.add_trace(go.Scatter3d(
        x=[1, 2, 3],
        y=[1, 1, 1],
        z=[0, 0, 0],
        mode='markers',
        marker=dict(
            size=20,
            color=heights,
            colorscale='Viridis',
            opacity=0.9
        ),
        text=rooms
    ))

    fig.update_layout(
        title="3D Building Plan Representation",
        scene=dict(
            xaxis_title="Rooms",
            yaxis_title="Layout",
            zaxis_title="Area (sq.ft)"
        )
    )

    fig.write_html("static/images/3d_plan.html")
