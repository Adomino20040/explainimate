
from manim import *

class ExplainScene(Scene):
    def construct(self):
        # ------------------------------------------------------------
        # SECTION 1: HOOK
        # ------------------------------------------------------------
        title_s1 = Text("Understanding the Circle", font_size=36, color=BLUE).to_edge(UP, buff=0.8)
        subtitle_s1 = Text("What defines a circle and its unique properties?", font_size=24, color=WHITE).next_to(title_s1, DOWN, buff=0.3)
        
        hook_circle = Circle(radius=1.5, color=TEAL, stroke_width=4).shift(DOWN * 0.3)
        hook_dot = Dot(hook_circle.get_center(), color=RED, radius=0.08)
        
        caption_s1 = Text("Hook: A circle is one of the most fundamental shapes in geometry.", font_size=22, color=YELLOW).to_edge(DOWN, buff=0.5)
        
        self.play(Write(title_s1), Write(subtitle_s1))
        self.wait(1)
        self.play(Create(hook_circle), FadeIn(hook_dot))
        self.play(hook_circle.animate.scale(1.15), run_time=1)
        self.play(hook_circle.animate.scale(1 / 1.15), run_time=1)
        self.play(FadeIn(caption_s1))
        self.wait(3)
        self.play(
            FadeOut(title_s1),
            FadeOut(subtitle_s1),
            FadeOut(hook_circle),
            FadeOut(hook_dot),
            FadeOut(caption_s1)
        )
        self.wait(0.5)

        # ------------------------------------------------------------
        # SECTION 2: INTUITION (DEFINITION BY TRACING)
        # ------------------------------------------------------------
        title_s2 = Text("Intuition: Equal Distance from Center", font_size=32, color=BLUE).to_edge(UP, buff=0.6)
        caption_s2 = Text("A circle is the set of all points at a fixed distance (radius) from a central point.", font_size=22, color=YELLOW).to_edge(DOWN, buff=0.5)
        
        center_pt = LEFT * 1.5 + DOWN * 0.2
        center_dot = Dot(center_pt, color=RED, radius=0.09)
        center_label = Text("Center (O)", font_size=18, color=RED).next_to(center_dot, DOWN, buff=0.15)
        
        angle_tracker = ValueTracker(0)
        radius_val = 2.0
        
        def get_radius_line():
            ang = angle_tracker.get_value()
            end_p = center_pt + radius_val * np.array([np.cos(ang), np.sin(ang), 0])
            return Line(center_pt, end_p, color=YELLOW, stroke_width=4)
            
        def get_radius_dot():
            ang = angle_tracker.get_value()
            end_p = center_pt + radius_val * np.array([np.cos(ang), np.sin(ang), 0])
            return Dot(end_p, color=YELLOW, radius=0.08)
            
        radius_line = always_redraw(get_radius_line)
        radius_dot = always_redraw(get_radius_dot)
        
        circle_path = Circle(radius=radius_val, color=BLUE, stroke_width=4).move_to(center_pt)
        
        r_info_box = VGroup(
            Text("Radius (r)", font_size=24, color=YELLOW),
            Text("Distance from center", font_size=18, color=WHITE),
            Text("is ALWAYS constant", font_size=18, color=GREEN)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_edge(RIGHT, buff=1.0)
        
        self.play(Write(title_s2), FadeIn(caption_s2))
        self.play(FadeIn(center_dot), Write(center_label))
        self.add(radius_line, radius_dot)
        self.wait(0.5)
        
        self.play(
            angle_tracker.animate.set_value(2 * PI),
            Create(circle_path),
            run_time=5,
            rate_func=linear
        )
        
        self.play(Write(r_info_box))
        self.wait(3)
        
        self.play(
            FadeOut(title_s2),
            FadeOut(caption_s2),
            FadeOut(center_dot),
            FadeOut(center_label),
            FadeOut(radius_line),
            FadeOut(radius_dot),
            FadeOut(circle_path),
            FadeOut(r_info_box)
        )
        self.wait(0.5)

        # ------------------------------------------------------------
        # SECTION 3: WORKED EXAMPLE & KEY PROPERTIES
        # ------------------------------------------------------------
        title_s3 = Text("Key Properties: Radius, Diameter, Area", font_size=32, color=BLUE).to_edge(UP, buff=0.6)
        caption_s3 = Text("Exploring the fundamental elements that define circle size.", font_size=22, color=YELLOW).to_edge(DOWN, buff=0.5)
        
        demo_center = LEFT * 3 + DOWN * 0.3
        demo_circle = Circle(radius=1.8, color=BLUE, stroke_width=4).move_to(demo_center)
        demo_dot = Dot(demo_center, color=RED, radius=0.08)
        
        radius_seg = Line(demo_center, demo_center + RIGHT * 1.8, color=YELLOW, stroke_width=4)
        diameter_seg = Line(demo_center + LEFT * 1.8, demo_center + RIGHT * 1.8, color=GREEN, stroke_width=4)
        
        p1 = Text("1. Radius (r): Center to boundary", font_size=20, color=YELLOW)
        p2 = Text("2. Diameter (d) = 2 * r Across center", font_size=20, color=GREEN)
        p3 = Text("3. Circumference (C) = 2 * pi * r Boundary length", font_size=20, color=ORANGE)
        p4 = Text("4. Area (A) = pi * r^2 Surface region", font_size=20, color=PURPLE)
        
        props_group = VGroup(p1, p2, p3, p4).arrange(DOWN, aligned_edge=LEFT, buff=0.4).shift(RIGHT * 1.2 + DOWN * 0.2)
        
        self.play(Write(title_s3), FadeIn(caption_s3))
        self.play(Create(demo_circle), FadeIn(demo_dot))
        
        # Radius
        self.play(Create(radius_seg), Write(p1))
        self.wait(1.5)
        
        # Diameter
        self.play(Transform(radius_seg, diameter_seg), Write(p2))
        self.wait(1.5)
        
        # Circumference
        self.play(demo_circle.animate.set_color(ORANGE).set_stroke(width=6), Write(p3))
        self.wait(1.5)
        
        # Area
        demo_circle_filled = demo_circle.copy().set_fill(PURPLE, opacity=0.4)
        self.play(FadeIn(demo_circle_filled), Write(p4))
        self.wait(3)
        
        self.play(
            FadeOut(title_s3),
            FadeOut(caption_s3),
            FadeOut(demo_circle),
            FadeOut(demo_circle_filled),
            FadeOut(demo_dot),
            FadeOut(radius_seg),
            FadeOut(props_group)
        )
        self.wait(0.5)

        # ------------------------------------------------------------
        # SECTION 4: KEY IDEA (THE RATIO PI)
        # ------------------------------------------------------------
        title_s4 = Text("Key Idea: The Magic Ratio Pi (pi)", font_size=32, color=BLUE).to_edge(UP, buff=0.6)
        caption_s4 = Text("Dividing Circumference by Diameter ALWAYS gives Pi (~ 3.14159).", font_size=22, color=YELLOW).to_edge(DOWN, buff=0.5)
        
        eq_text1 = Text("Circumference / Diameter = pi", font_size=26, color=WHITE)
        eq_text2 = Text("pi approx 3.14159", font_size=28, color=YELLOW)
        
        eq_group = VGroup(eq_text1, eq_text2).arrange(DOWN, buff=0.25).shift(UP * 1.2)
        eq_box = SurroundingRectangle(eq_group, color=BLUE, buff=0.3)
        
        base_line = Line(LEFT * 3.14, RIGHT * 3.14, color=ORANGE, stroke_width=6).shift(DOWN * 1.2)
        c_label = Text("Circumference (C) = 3.14 * Diameter", font_size=18, color=ORANGE).next_to(base_line, UP, buff=0.15)
        
        d1 = Line(LEFT * 3.14, LEFT * 3.14 + RIGHT * 2.0, color=GREEN, stroke_width=8).shift(DOWN * 1.7)
        d2 = Line(LEFT * 3.14 + RIGHT * 2.0, LEFT * 3.14 + RIGHT * 4.0, color=GREEN, stroke_width=8).shift(DOWN * 1.7)
        d3 = Line(LEFT * 3.14 + RIGHT * 4.0, LEFT * 3.14 + RIGHT * 6.0, color=GREEN, stroke_width=8).shift(DOWN * 1.7)
        d_extra = Line(LEFT * 3.14 + RIGHT * 6.0, RIGHT * 3.14, color=RED, stroke_width=8).shift(DOWN * 1.7)
        
        lbl_d1 = Text("1 x d", font_size=16, color=GREEN).next_to(d1, DOWN, buff=0.15)
        lbl_d2 = Text("2 x d", font_size=16, color=GREEN).next_to(d2, DOWN, buff=0.15)
        lbl_d3 = Text("3 x d", font_size=16, color=GREEN).next_to(d3, DOWN, buff=0.15)
        lbl_ext = Text("0.14159 x d", font_size=14, color=RED).next_to(d_extra, DOWN, buff=0.15)
        
        self.play(Write(title_s4), FadeIn(caption_s4))
        self.play(Write(eq_text1), Write(eq_text2), Create(eq_box))
        self.wait(1.5)
        
        self.play(Create(base_line), Write(c_label))
        self.wait(1)
        
        self.play(
            Create(d1), Write(lbl_d1),
            Create(d2), Write(lbl_d2),
            Create(d3), Write(lbl_d3)
        )
        self.wait(1)
        self.play(Create(d_extra), Write(lbl_ext))
        self.wait(3)
        
        self.play(
            FadeOut(title_s4),
            FadeOut(caption_s4),
            FadeOut(eq_group),
            FadeOut(eq_box),
            FadeOut(base_line),
            FadeOut(c_label),
            FadeOut(d1), FadeOut(d2), FadeOut(d3), FadeOut(d_extra),
            FadeOut(lbl_d1), FadeOut(lbl_d2), FadeOut(lbl_d3), FadeOut(lbl_ext)
        )
        self.wait(0.5)

        # ------------------------------------------------------------
        # SECTION 5: RECAP / SUMMARY
        # ------------------------------------------------------------
        title_s5 = Text("Summary: What We Learned", font_size=32, color=BLUE).to_edge(UP, buff=0.6)
        caption_s5 = Text("Circles are symmetric, constant-radius shapes governed by Pi.", font_size=22, color=YELLOW).to_edge(DOWN, buff=0.5)
        
        r1 = Text("1. Circle: All points at equal distance (radius) from center.", font_size=20, color=WHITE)
        r2 = Text("2. Diameter (d): Twice the radius (d = 2 * r).", font_size=20, color=WHITE)
        r3 = Text("3. Circumference C = 2 * pi * r,  Area A = pi * r^2.", font_size=20, color=WHITE)
        r4 = Text("4. Pi (pi approx 3.14159): Constant ratio of C to d.", font_size=20, color=YELLOW)
        
        recap_group = VGroup(r1, r2, r3, r4).arrange(DOWN, aligned_edge=LEFT, buff=0.4).shift(DOWN * 0.1)
        recap_box = SurroundingRectangle(recap_group, color=BLUE, buff=0.3)
        
        self.play(Write(title_s5), FadeIn(caption_s5))
        self.play(Create(recap_box))
        
        for item in recap_group:
            self.play(Write(item), run_time=1.2)
            self.wait(0.8)
            
        self.wait(3)