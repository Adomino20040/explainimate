
from manim import *
import numpy as np


class ExplainScene(Scene):
    def construct(self):
        # 1. Title
        title = Text("From Circular Motion to Sine Wave", font_size=32, weight=BOLD)
        title.to_edge(UP, buff=0.35)
        self.play(Write(title), run_time=1)

        # 2. Geometry parameters & Setup
        circle_center = np.array([-4.3, -0.4, 0])
        radius = 1.3

        # Unit circle
        circle = Circle(radius=radius, color=BLUE, stroke_width=3).move_to(
            circle_center
        )
        cross_h = Line(
            circle_center + LEFT * 1.5,
            circle_center + RIGHT * 1.5,
            color=GREY,
            stroke_width=1.5,
        )
        cross_v = Line(
            circle_center + DOWN * 1.5,
            circle_center + UP * 1.5,
            color=GREY,
            stroke_width=1.5,
        )
        circle_label = Text("Unit Circle", font_size=20, color=BLUE).next_to(
            circle, UP, buff=0.25
        )

        # Sine wave axes
        axes = Axes(
            x_range=[0, 4 * np.pi + 0.2, np.pi],
            y_range=[-1, 1, 1],
            x_length=6.4,
            y_length=2.6,
            axis_config={"color": GREY, "stroke_width": 2},
        ).move_to(np.array([2.3, -0.4, 0]))

        # X-axis custom tick labels
        x_ticks_data = [
            (0, "0"),
            (np.pi, "π"),
            (2 * np.pi, "2π"),
            (3 * np.pi, "3π"),
            (4 * np.pi, "4π"),
        ]
        x_labels = VGroup()
        for val, txt in x_ticks_data:
            lbl = Text(txt, font_size=18, color=GREY_A)
            lbl.next_to(axes.c2p(val, 0), DOWN, buff=0.2)
            x_labels.add(lbl)

        axis_label_x = Text("Angle θ", font_size=18, color=WHITE).next_to(
            axes.x_axis.get_end(), RIGHT, buff=0.15
        )
        axis_label_y = Text("sin(θ)", font_size=18, color=YELLOW).next_to(
            axes.y_axis.get_top(), UP, buff=0.15
        )

        self.play(
            Create(circle),
            Create(cross_h),
            Create(cross_v),
            FadeIn(circle_label),
            Create(axes),
            FadeIn(x_labels),
            FadeIn(axis_label_x),
            FadeIn(axis_label_y),
            run_time=2,
        )

        # 3. Dynamic Tracking Elements
        theta = ValueTracker(0.0)

        def get_circle_point():
            t = theta.get_value()
            return circle_center + np.array(
                [radius * np.cos(t), radius * np.sin(t), 0]
            )

        def get_graph_point():
            t = theta.get_value()
            return axes.c2p(t, np.sin(t))

        def get_height_line():
            cp = get_circle_point()
            base = np.array([cp[0], circle_center[1], 0])
            if np.linalg.norm(cp - base) < 1e-4:
                return VMobject()
            return Line(base, cp, color=YELLOW, stroke_width=3.5)

        def get_sine_curve():
            t = theta.get_value()
            if t < 0.04:
                return VMobject()
            return axes.plot(
                lambda x: np.sin(x),
                x_range=[0, t],
                color=YELLOW,
                stroke_width=3.5,
            )

        radius_arm = always_redraw(
            lambda: Line(
                circle_center, get_circle_point(), color=WHITE, stroke_width=2.5
            )
        )
        circle_dot = always_redraw(
            lambda: Dot(get_circle_point(), color=RED, radius=0.08)
        )
        graph_dot = always_redraw(
            lambda: Dot(get_graph_point(), color=RED, radius=0.08)
        )
        height_line = always_redraw(get_height_line)
        sine_curve = always_redraw(get_sine_curve)
        connector = always_redraw(
            lambda: DashedLine(
                get_circle_point(),
                get_graph_point(),
                color=RED_B,
                stroke_width=2,
                dash_length=0.1,
            )
        )

        height_text = Text("Height = sin(θ)", font_size=18, color=YELLOW).next_to(
            circle_label, DOWN, buff=0.12
        )

        self.play(
            Create(radius_arm),
            Create(circle_dot),
            Create(height_line),
            Create(graph_dot),
            Create(connector),
            FadeIn(height_text),
            run_time=1.5,
        )
        self.add(sine_curve)

        # 4. First Cycle Animation (0 to 2*PI)
        self.play(
            theta.animate.set_value(2 * np.pi),
            run_time=7,
            rate_func=linear,
        )

        # Highlight 1 full period
        cycle_brace = BraceBetweenPoints(
            axes.c2p(0, -1.1), axes.c2p(2 * np.pi, -1.1), DOWN
        )
        cycle_text = Text(
            "1 Period (2π radians)", font_size=16, color=BLUE_B
        ).next_to(cycle_brace, DOWN, buff=0.1)
        self.play(FadeIn(cycle_brace), FadeIn(cycle_text), run_time=1)
        self.wait(1)

        # 5. Second Cycle Animation (2*PI to 4*PI)
        self.play(
            theta.animate.set_value(4 * np.pi),
            run_time=7,
            rate_func=linear,
        )
        self.wait(0.5)

        # 6. Summary Conclusion
        summary = Text(
            "The sine wave maps the vertical height of circular motion across time.",
            font_size=20,
            color=GREEN,
        )
        summary.to_edge(DOWN, buff=0.3)
        self.play(FadeIn(summary), run_time=1.5)
        self.wait(3)