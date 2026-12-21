from manim import *

class StudioScene(Scene):
    def construct(self):
        title = Text("IDEA → MOTION", font_size=48, weight=BOLD)
        title.set_color_by_gradient("#F4E9D2", "#D8BD83")
        subtitle = Text("A visual story, built frame by frame.", font_size=24, color=GREY_B)
        subtitle.next_to(title, DOWN, buff=0.35)
        line = Line(LEFT * 3.2, RIGHT * 3.2, color="#D8BD83", stroke_width=3)
        line.next_to(subtitle, DOWN, buff=0.55)
        self.play(FadeIn(title, shift=UP), run_time=1)
        self.play(Write(subtitle), Create(line), run_time=1.2)
        self.wait(1)
        self.play(FadeOut(VGroup(title, subtitle, line)), run_time=0.8)
