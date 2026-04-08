import streamlit as st
import plotly.graph_objects as go
import numpy as np

st.set_page_config(page_title="Plotly Animation Demo", layout="wide")

st.title("5 Plotly Animations in Streamlit")

animation_choice = st.selectbox(
    "Choose an animation",
    [
        "Rotating 3D Helix",
        "Moving Sine Wave",
        "Bouncing Ball",
        "Orbiting Planets",
        "Expanding Spiral",
    ],
)

num_frames = 60


def animation_buttons(frame_duration=50):
    return [
        {
            "type": "buttons",
            "buttons": [
                {
                    "label": "Play",
                    "method": "animate",
                    "args": [
                        None,
                        {
                            "frame": {"duration": frame_duration, "redraw": True},
                            "fromcurrent": True,
                        },
                    ],
                },
                {
                    "label": "Pause",
                    "method": "animate",
                    "args": [
                        [None],
                        {
                            "frame": {"duration": 0, "redraw": False},
                            "mode": "immediate",
                        },
                    ],
                },
            ],
        }
    ]


def rotating_3d_helix():
    t = np.linspace(0, 8 * np.pi, 200)
    x = np.cos(t)
    y = np.sin(t)
    z = np.linspace(-2, 2, 200)

    frames = []
    for i in range(num_frames):
        angle = 2 * np.pi * i / num_frames
        x_rot = x * np.cos(angle) - y * np.sin(angle)
        y_rot = x * np.sin(angle) + y * np.cos(angle)

        frames.append(
            go.Frame(
                data=[
                    go.Scatter3d(
                        x=x_rot,
                        y=y_rot,
                        z=z,
                        mode="lines",
                    )
                ],
                name=str(i),
            )
        )

    fig = go.Figure(
        data=[
            go.Scatter3d(
                x=x,
                y=y,
                z=z,
                mode="lines",
            )
        ],
        frames=frames,
    )

    fig.update_layout(
        title="Rotating 3D Helix",
        scene=dict(
            xaxis=dict(range=[-1.5, 1.5]),
            yaxis=dict(range=[-1.5, 1.5]),
            zaxis=dict(range=[-2.5, 2.5]),
            aspectmode="cube",
        ),
        updatemenus=animation_buttons(50),
        margin=dict(l=0, r=0, t=50, b=0),
    )
    return fig


def moving_sine_wave():
    x = np.linspace(0, 4 * np.pi, 300)

    frames = []
    for i in range(num_frames):
        phase = 2 * np.pi * i / num_frames
        y = np.sin(x + phase)

        frames.append(
            go.Frame(
                data=[
                    go.Scatter(
                        x=x,
                        y=y,
                        mode="lines",
                    )
                ],
                name=str(i),
            )
        )

    fig = go.Figure(
        data=[
            go.Scatter(
                x=x,
                y=np.sin(x),
                mode="lines",
            )
        ],
        frames=frames,
    )

    fig.update_layout(
        title="Moving Sine Wave",
        xaxis=dict(range=[0, 4 * np.pi]),
        yaxis=dict(range=[-1.5, 1.5]),
        updatemenus=animation_buttons(50),
        margin=dict(l=0, r=0, t=50, b=0),
    )
    return fig


def bouncing_ball():
    x_positions = np.linspace(0, 10, num_frames)
    y_positions = np.abs(np.sin(np.linspace(0, 3 * np.pi, num_frames))) * 5

    frames = []
    for i in range(num_frames):
        frames.append(
            go.Frame(
                data=[
                    go.Scatter(
                        x=[x_positions[i]],
                        y=[y_positions[i]],
                        mode="markers",
                        marker=dict(size=20),
                    )
                ],
                name=str(i),
            )
        )

    fig = go.Figure(
        data=[
            go.Scatter(
                x=[x_positions[0]],
                y=[y_positions[0]],
                mode="markers",
                marker=dict(size=20),
            )
        ],
        frames=frames,
    )

    fig.update_layout(
        title="Bouncing Ball",
        xaxis=dict(range=[0, 10]),
        yaxis=dict(range=[0, 6]),
        updatemenus=animation_buttons(60),
        margin=dict(l=0, r=0, t=50, b=0),
    )
    return fig


def orbiting_planets():
    theta = np.linspace(0, 2 * np.pi, 200)
    orbit1_x = 2 * np.cos(theta)
    orbit1_y = 2 * np.sin(theta)
    orbit2_x = 4 * np.cos(theta)
    orbit2_y = 4 * np.sin(theta)

    frames = []
    for i in range(num_frames):
        angle = 2 * np.pi * i / num_frames

        p1_x = 2 * np.cos(angle)
        p1_y = 2 * np.sin(angle)

        p2_x = 4 * np.cos(angle / 2)
        p2_y = 4 * np.sin(angle / 2)

        frames.append(
            go.Frame(
                data=[
                    go.Scatter(x=[0], y=[0], mode="markers", marker=dict(size=28), name="Sun"),
                    go.Scatter(x=orbit1_x, y=orbit1_y, mode="lines", name="Orbit 1"),
                    go.Scatter(x=orbit2_x, y=orbit2_y, mode="lines", name="Orbit 2"),
                    go.Scatter(x=[p1_x], y=[p1_y], mode="markers", marker=dict(size=14), name="Planet 1"),
                    go.Scatter(x=[p2_x], y=[p2_y], mode="markers", marker=dict(size=18), name="Planet 2"),
                ],
                name=str(i),
            )
        )

    fig = go.Figure(
        data=[
            go.Scatter(x=[0], y=[0], mode="markers", marker=dict(size=28), name="Sun"),
            go.Scatter(x=orbit1_x, y=orbit1_y, mode="lines", name="Orbit 1"),
            go.Scatter(x=orbit2_x, y=orbit2_y, mode="lines", name="Orbit 2"),
            go.Scatter(x=[2], y=[0], mode="markers", marker=dict(size=14), name="Planet 1"),
            go.Scatter(x=[4], y=[0], mode="markers", marker=dict(size=18), name="Planet 2"),
        ],
        frames=frames,
    )

    fig.update_layout(
        title="Orbiting Planets",
        xaxis=dict(range=[-5, 5], scaleanchor="y"),
        yaxis=dict(range=[-5, 5]),
        updatemenus=animation_buttons(60),
        margin=dict(l=0, r=0, t=50, b=0),
        showlegend=False,
    )
    return fig


def expanding_spiral():
    t = np.linspace(0, 6 * np.pi, 400)

    frames = []
    for i in range(1, num_frames + 1):
        progress = i / num_frames
        current_t = t[: int(progress * len(t))]
        r = 0.15 * current_t

        x = r * np.cos(current_t)
        y = r * np.sin(current_t)

        frames.append(
            go.Frame(
                data=[
                    go.Scatter(
                        x=x,
                        y=y,
                        mode="lines+markers",
                        marker=dict(size=4),
                    )
                ],
                name=str(i),
            )
        )

    initial_t = t[:10]
    initial_r = 0.15 * initial_t
    initial_x = initial_r * np.cos(initial_t)
    initial_y = initial_r * np.sin(initial_t)

    fig = go.Figure(
        data=[
            go.Scatter(
                x=initial_x,
                y=initial_y,
                mode="lines+markers",
                marker=dict(size=4),
            )
        ],
        frames=frames,
    )

    fig.update_layout(
        title="Expanding Spiral",
        xaxis=dict(range=[-3.5, 3.5], scaleanchor="y"),
        yaxis=dict(range=[-3.5, 3.5]),
        updatemenus=animation_buttons(45),
        margin=dict(l=0, r=0, t=50, b=0),
    )
    return fig


if animation_choice == "Rotating 3D Helix":
    fig = rotating_3d_helix()
elif animation_choice == "Moving Sine Wave":
    fig = moving_sine_wave()
elif animation_choice == "Bouncing Ball":
    fig = bouncing_ball()
elif animation_choice == "Orbiting Planets":
    fig = orbiting_planets()
else:
    fig = expanding_spiral()

st.plotly_chart(fig, use_container_width=True)