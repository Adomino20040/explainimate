
from manim import *
import numpy as np


class ExplainScene(Scene):
    def construct(self):
        # -----------------------------------------------------------
        # Step 1: Title and Setup
        # -----------------------------------------------------------
        title = Text("Turning a Circle into a Square", font_size=32)
        title.to_edge(UP, buff=0.4)

        subtitle = Text("The Superellipse: |x|^p + |y|^p = 1", font_size=22, color=BLUE)
        subtitle.next_to(title, DOWN, buff=0.2)

        self.play(Write(title), FadeIn(subtitle, shift=UP * 0.2))
        self.wait(0.5)

        # -----------------------------------------------------------
        # Step 2: Coordinate Axes and Initial Circle (p = 2)
        # -----------------------------------------------------------
        axes_center = LEFT * 2.2 + DOWN * 0.4
        axes = Axes(
            x_range=[-1.4, 1.4, 1],
            y_range=[-1.4, 1.4, 1],
            x_length=4.4,
            y_length=4.4,
            tips=False,
            axis_config={"color": GREY_C, "stroke_width": 1.5},
        ).move_to(axes_center)

        # Labels for axes bounds
        lbl_x = Text("x", font_size=18, color=GREY_A).next_to(axes.c2p(1.3, 0), RIGHT, buff=0.1)
        lbl_y = Text("y", font_size=18, color=GREY_A).next_to(axes.c2p(0, 1.3), UP, buff=0.1)
        lbl_pos1 = Text("1", font_size=16, color=GREY_B).next_to(axes.c2p(1, 0), DR, buff=0.1)
        lbl_neg1 = Text("-1", font_size=16, color=GREY_B).next_to(axes.c2p(-1, 0), DL, buff=0.1)

        axes_group = VGroup(axes, lbl_x, lbl_y, lbl_pos1, lbl_neg1)

        # Tracker for the exponent p
        p_tracker = ValueTracker(2.0)

        # Reactive Superellipse function
        def get_superellipse():
            p_val = max(p_tracker.get_value(), 0.5)
            exp = 2.0 / p_val
            t_vals = np.linspace(0, 2 * np.pi, 256, endpoint=False)
            cos_t = np.cos(t_vals)
            sin_t = np.sin(t_vals)
            x_vals = np.sign(cos_t) * (np.abs(cos_t) ** exp)
            y_vals = np.sign(sin_t) * (np.abs(sin_t) ** exp)
            pts = [axes.c2p(xi, yi) for xi, yi in zip(x_vals, y_vals)]
            poly = VMobject(color=YELLOW, stroke_width=4)
            poly.set_points_as_corners([*pts, pts[0]])
            return poly

        shape = always_redraw(get_superellipse)

        self.play(Create(axes_group), run_time=1.2)
        self.play(Create(shape), run_time=1.2)
        self.wait(0.5)

        # -----------------------------------------------------------
        # Step 3: Information Panel on the Right
        # -----------------------------------------------------------
        panel_center = RIGHT * 3.3 + DOWN * 0.4
        panel_box = RoundedRectangle(
            corner_radius=0.2,
            height=3.8,
            width=4.6,
            color=GREY_D,
            fill_color=BLACK,
            fill_opacity=0.6,
        ).move_to(panel_center)

        formula_text = Text("|x|^p + |y|^p = 1", font_size=24, color=BLUE)
        formula_text.move_to(panel_box.get_top() + DOWN * 0.6)

        p_label = always_redraw(
            lambda: Text(
                f"Exponent p = {p_tracker.get_value():.1f}",
                font_size=22,
                color=YELLOW,
            ).next_to(formula_text, DOWN, buff=0.45)
        )

        def get_state_info():
            val = p_tracker.get_value()
            if val < 1.3:
                return "Diamond (p = 1)"
            elif abs(val - 2.0) < 0.2:
                return "Circle (p = 2)"
            elif val < 7.0:
                return "Squircle (Bulging)"
            else:
                return "Square (p → ∞)"

        state_label = always_redraw(
            lambda: Text(
                get_state_info(),
                font_size=20,
                color=GREEN,
            ).next_to(p_label, DOWN, buff=0.35)
        )

        desc_text = Text(
            "Higher p pushes diagonals\ntoward the corners (±1, ±1)",
            font_size=16,
            color=GREY_A,
            line_spacing=0.9,
        ).next_to(state_label, DOWN, buff=0.35)

        self.play(
            Create(panel_box),
            Write(formula_text),
            FadeIn(p_label),
            FadeIn(state_label),
            FadeIn(desc_text),
            run_time=1.5,
        )
        self.wait(0.8)

        # -----------------------------------------------------------
        # Step 4: Morph Circle into Square (p goes 2 -> 16)
        # -----------------------------------------------------------
        # Four corner markers showing where corners emerge
        c1 = Dot(axes.c2p(1, 1), color=RED, radius=0.06)
        c2 = Dot(axes.c2p(-1, 1), color=RED, radius=0.06)
        c3 = Dot(axes.c2p(-1, -1), color=RED, radius=0.06)
        c4 = Dot(axes.c2p(1, -1), color=RED, radius=0.06)
        corners = VGroup(c1, c2, c3, c4)

        corner_label = Text("Corners (±1, ±1)", font_size=16, color=RED).next_to(
            c1, UR, buff=0.1
        )

        self.play(FadeIn(corners), FadeIn(corner_label), run_time=0.8)

        # Smooth expansion into square
        self.play(
            p_tracker.animate.set_value(16.0),
            run_time=4.5,
            rate_func=linear,
        )
        self.wait(0.8)

        # -----------------------------------------------------------
        # Step 5: Highlight True Square Comparison
        # -----------------------------------------------------------
        true_square = Square(
            side_length=axes.c2p(1, 0)[0] - axes.c2p(-1, 0)[0],
            color=WHITE,
            stroke_width=2,
        ).move_to(axes.c2p(0, 0))

        match_note = Text(
            "Edges flatten against boundaries",
            font_size=18,
            color=WHITE,
        ).next_to(axes, DOWN, buff=0.25)

        self.play(Create(true_square), Write(match_note), run_time=1.2)
        self.wait(1.0)
        self.play(FadeOut(true_square), FadeOut(match_note), run_time=0.8)

        # -----------------------------------------------------------
        # Step 6: Morphing back down through Diamond (p = 1) and reset
        # -----------------------------------------------------------
        # Show that p=1 gives a diamond (taxicab/L1 norm)
        self.play(
            p_tracker.animate.set_value(1.0),
            run_time=4.0,
            rate_func=linear,
        )
        self.wait(0.8)

        # Return through circle back to square for a cohesive finale
        self.play(
            p_tracker.animate.set_value(20.0),
            run_time=4.0,
            rate_func=linear,
        )
        self.wait(0.5)

        # -----------------------------------------------------------
        # Step 7: Summary Takeaway
        # -----------------------------------------------------------
        self.play(FadeOut(corners), FadeOut(corner_label), run_time=0.6)

        summary = Text(
            "As p increases from 2 to ∞, the shape transitions from circle to square.",
            font_size=20,
            color=YELLOW,
        )
        summary.to_edge(DOWN, buff=0.4)

        self.play(Write(summary), run_time=1.5)
        self.wait(2.0)