
from manim import *

class ExplainScene(Scene):
    def construct(self):
        # Title
        title = Text("Bubble sort", font_size=36).to_edge(UP)
        self.play(Create(title))
        self.wait(1)

        # Data
        values = [5, 2, 6, 1, 4, 3]
        n = len(values)
        spacing = 0.9
        bar_width = 0.5
        bar_height_factor = 0.5   # each unit = 0.5 length

        bars = []
        labels = []
        for i, v in enumerate(values):
            bar = Rectangle(
                width=bar_width,
                height=v * bar_height_factor,
                fill_color=BLUE,
                fill_opacity=0.8,
                stroke_color=WHITE,
            ).align_to(ORIGIN, DOWN)  # bottom at y=0
            bar.shift(RIGHT * (i - (n - 1) / 2) * spacing)
            bars.append(bar)

            lab = Text(str(v), font_size=24)
            lab.next_to(bar, DOWN, buff=0.2)
            labels.append(lab)

        # Show bars and numbers
        self.play(FadeIn(VGroup(*bars, *labels)), run_time=2)
        self.wait(0.5)

        # Helper for moving a label with its bar
        def label_target_pos(bar):
            return bar.get_center() + DOWN * 0.6

        # Bubble sort animation
        for pass_i in range(n - 1):
            for j in range(n - 1 - pass_i):
                # Highlight the two bars being compared
                self.play(
                    bars[j].animate.set_fill(YELLOW),
                    bars[j + 1].animate.set_fill(YELLOW),
                    run_time=0.4,
                )
                self.wait(0.2)

                # Swap if left bar is taller
                if values[j] > values[j + 1]:
                    # target positions
                    pos_left = bars[j].get_center()
                    pos_right = bars[j + 1].get_center()

                    # animate swap of bars and their labels
                    self.play(
                        bars[j].animate.move_to(pos_right),
                        bars[j + 1].animate.move_to(pos_left),
                        labels[j].animate.move_to(label_target_pos(bars[j + 1])),
                        labels[j + 1].animate.move_to(label_target_pos(bars[j])),
                        run_time=0.6,
                    )

                    # swap objects in our python lists
                    bars[j], bars[j + 1] = bars[j + 1], bars[j]
                    labels[j], labels[j + 1] = labels[j + 1], labels[j]
                    values[j], values[j + 1] = values[j + 1], values[j]

                # Return to normal colour (unless already fixed)
                self.play(
                    bars[j].animate.set_fill(BLUE),
                    bars[j + 1].animate.set_fill(BLUE),
                    run_time=0.2,
                )
                self.wait(0.1)

            # The rightmost bar of this pass is now sorted
            sorted_idx = n - 1 - pass_i
            self.play(bars[sorted_idx].animate.set_fill(GREEN), run_time=0.4)
            self.wait(0.3)

        # All bars are sorted – final green colour
        self.play(*[b.animate.set_fill(GREEN) for b in bars], run_time=0.8)

        # End message
        done = Text("Sorted!", font_size=36, color=GREEN).to_edge(DOWN)
        self.play(FadeIn(done), run_time=1)
        self.wait(2)