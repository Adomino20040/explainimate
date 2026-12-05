
from manim import *

class ExplainScene(Scene):
    def construct(self):
        # ---------- Settings ----------
        cell_size = 0.6
        font_sz = 24
        input_rows, input_cols = 6, 6
        filter_sz = 3
        output_rows = input_rows - filter_sz + 1
        output_cols = input_cols - filter_sz + 1
        colors = {
            "input": LIGHT_GRAY,
            "filter": BLUE,
            "highlight": GREEN,
            "output": YELLOW,
        }

        # ---------- Title ----------
        title = Text("How a 3×3 filter slides over a 6×6 image", font_size=30).to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # ---------- Helper to make a grid ----------
        def make_grid(rows, cols, start=0, prefix="", fill_color=LIGHT_GRAY):
            squares = VGroup()
            labels = VGroup()
            origin = LEFT * (cols - 1) * cell_size / 2 + UP * (rows - 1) * cell_size / 2
            for r in range(rows):
                for c in range(cols):
                    sq = Square(cell_size, stroke_color=WHITE, fill_color=fill_color, fill_opacity=0.7)
                    sq.move_to(origin + RIGHT * c * cell_size + DOWN * r * cell_size)
                    squares.add(sq)
                    txt = Text(f"{prefix}{start + r * cols + c}", font_size=font_sz)
                    txt.move_to(sq.get_center())
                    labels.add(txt)
            return squares, labels

        # ---------- Input image ----------
        input_squares, input_labels = make_grid(input_rows, input_cols, start=0)
        input_group = VGroup(input_squares, input_labels).shift(LEFT * 3)
        self.play(FadeIn(input_group, shift=UP), run_time=1)
        self.wait(0.5)

        # ---------- Filter (weights) ----------
        filter_squares, filter_labels = make_grid(filter_sz, filter_sz, start=1, prefix="w")
        filter_group = VGroup(filter_squares, filter_labels).next_to(input_group, RIGHT, buff=1)
        filter_rect = Rectangle(
            width=filter_sz * cell_size,
            height=filter_sz * cell_size,
            stroke_width=4,
            stroke_color=colors["filter"],
            fill_color=colors["filter"],
            fill_opacity=0.2,
        )
        filter_rect.move_to(filter_group.get_center())
        self.play(FadeIn(filter_group, shift=UP), Create(filter_rect), run_time=1)
        self.wait(0.5)

        # ---------- Output feature map ----------
        out_squares, out_labels = make_grid(output_rows, output_cols, start=0, fill_color=colors["output"])
        # make output labels invisible initially
        for lab in out_labels:
            lab.set_opacity(0)
        output_group = VGroup(out_squares, out_labels).next_to(filter_group, RIGHT, buff=1)
        self.play(FadeIn(out_squares, shift=UP), run_time=0.8)
        self.wait(0.5)

        # ---------- Highlight rectangle ----------
        highlight = Rectangle(
            width=filter_sz * cell_size,
            height=filter_sz * cell_size,
            stroke_width=4,
            stroke_color=colors["highlight"],
            fill_color=colors["highlight"],
            fill_opacity=0.15,
        )
        # start at top‑left corner of the input image
        start_center = input_squares[0].get_center() + RIGHT * (filter_sz - 1) * cell_size / 2 + DOWN * (filter_sz - 1) * cell_size / 2
        highlight.move_to(start_center)
        self.play(Create(highlight), run_time=0.8)
        self.wait(0.3)

        # ---------- Sliding animation ----------
        # pre‑compute centre positions for each filter placement
        positions = []
        for r in range(output_rows):
            for c in range(output_cols):
                target = (
                    input_squares[0].get_center()
                    + RIGHT * (c + (filter_sz - 1) / 2) * cell_size
                    + DOWN * (r + (filter_sz - 1) / 2) * cell_size
                )
                positions.append((r, c, target))

        for r, c, target in positions:
            # move highlight
            self.play(highlight.animate.move_to(target), run_time=0.6)

            # show a temporary "compute" text
            compute = Text("compute", font_size=20, color=WHITE).move_to(highlight.get_center())
            self.play(FadeIn(compute, scale=0.5), run_time=0.4)
            self.wait(0.2)
            self.play(FadeOut(compute), run_time=0.2)

            # place a placeholder result in the output cell
            out_idx = r * output_cols + c
            out_label = out_labels[out_idx]
            out_label.become(Text("·", font_size=font_sz, color=BLACK).move_to(out_squares[out_idx].get_center()))
            self.play(FadeIn(out_label), run_time=0.3)

            # optional: replace placeholder with a number (e.g., 42)
            number = Text("42", font_size=font_sz, color=BLACK).move_to(out_squares[out_idx].get_center())
            self.play(Transform(out_label, number), run_time=0.4)

            self.wait(0.2)

        # ---------- End ----------
        self.wait(1)