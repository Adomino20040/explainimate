
from manim import *
import numpy as np

class ExplainScene(Scene):
    def construct(self):
        # ---------- Step 1: Title ----------
        title = Text("Circle → Sine Wave", font_size=36).to_edge(UP)
        self.play(Write(title), run_time=2)
        self.wait(0.5)

        # ---------- Step 2: Draw unit circle ----------
        circle_center = LEFT * 3
        radius = 2
        circle = Circle(radius=radius, color=BLUE).move_to(circle_center)
        circ_label = Text("Unit Circle", font_size=30, color=BLUE).next_to(circle, UP)
        self.play(Create(circle), Write(circ_label), run_time=2)
        self.wait(0.5)

        # ---------- Step 3: Setup sine wave axes ----------
        wave_axes = Axes(
            x_range=[0, 2 * np.pi, np.pi / 2],
            y_range=[-1.2, 1.2, 0.5],
            x_length=8,
            y_length=4,
            tips=False,
            x_axis_config={"include_numbers": False},
            y_axis_config={"include_numbers": False},
        ).shift(RIGHT * 2)

        # Custom x‑tick labels
        x_ticks = VGroup(
            Text("0", font_size=24).move_to(wave_axes.c2p(0, 0)),
            Text("π/2", font_size=24).move_to(wave_axes.c2p(np.pi/2, 0)),
            Text("π", font_size=24).move_to(wave_axes.c2p(np.pi, 0)),
            Text("3π/2", font_size=24).move_to(wave_axes.c2p(3*np.pi/2, 0)),
            Text("2π", font_size=24).move_to(wave_axes.c2p(2*np.pi, 0)),
        )
        # Custom y‑tick labels
        y_ticks = VGroup(
            Text("1", font_size=24).move_to(wave_axes.c2p(0, 1)),
            Text("-1", font_size=24).move_to(wave_axes.c2p(0, -1)),
        )
        wave_label = Text("Sine Wave", font_size=30, color=GREEN).next_to(wave_axes, UP)
        self.play(Create(wave_axes), Write(wave_label), run_time=2)
        self.play(Write(x_ticks), Write(y_ticks), run_time=1.5)
        self.wait(0.5)

        # ---------- Step 4: Moving point on circle ----------
        theta = ValueTracker(0)

        moving_dot = always_redraw(lambda: Dot(
            circle_center + radius * np.array([np.cos(theta.get_value()),
                                               np.sin(theta.get_value()), 0]),
            color=YELLOW,
            radius=0.08,
        ))

        wave_dot = always_redraw(lambda: Dot(
            wave_axes.c2p(theta.get_value(), np.sin(theta.get_value())),
            color=RED,
            radius=0.08,
        ))

        proj_line = always_redraw(lambda: Line(
            moving_dot.get_center(),
            wave_dot.get_center(),
            color=WHITE,
        ))

        sine_trace = TracedPath(
            lambda: wave_dot.get_center(),
            stroke_color=GREEN,
            stroke_width=4,
            dissipating_time=0,
        )

        angle_label = always_redraw(lambda: Text(
            f"θ = {theta.get_value():.2f}",
            font_size=24,
            color=YELLOW,
        ).next_to(moving_dot, RIGHT))

        self.play(FadeIn(moving_dot), FadeIn(wave_dot), run_time=1)
        self.play(Create(proj_line), Write(angle_label), run_time=1)
        self.add(sine_trace)

        # ---------- Step 5: Animate the motion ----------
        self.play(
            theta.animate.set_value(2 * np.pi),
            run_time=12,
            rate_func=linear,
        )
        self.wait(1)

        # ---------- Step 6: Highlight relationship ----------
        relation = Text("y = sin(θ)", font_size=30, color=GREEN).to_edge(DOWN)
        self.play(Write(relation), run_time=2)
        self.wait(2)

        # ---------- Summary ----------
        summary = Text(
            "A point’s vertical coordinate on the circle traces a sine wave.",
            font_size=28,
        ).to_edge(DOWN, buff=1)
        self.play(Write(summary), run_time=3)
        self.wait(2)