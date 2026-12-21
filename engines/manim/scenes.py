import os
from manim import *

class StudioScene(Scene):
    def construct(self):
        total_duration = max(1.5, float(os.environ.get("STUDIO_DURATION", "5")))
        headline = os.environ.get("STUDIO_HEADLINE", "IDEA → MOTION")
        subtitle_text = os.environ.get("STUDIO_SUBTITLE", "A visual story, built frame by frame.")
        background = os.environ.get("STUDIO_BACKGROUND", "#10131f")
        accent = os.environ.get("STUDIO_ACCENT", "#d8bd83")

        config.background_color = background

        # Scale animation timing to the requested job duration.
        intro_time = total_duration * 0.20
        build_time = total_duration * 0.27
        outro_time = total_duration * 0.18
        hold_time = max(0, total_duration - intro_time - build_time - outro_time)

        title = Text(headline, font_size=48, weight=BOLD)
        title.set_color_by_gradient("#F4E9D2", accent)
        subtitle = Text(subtitle_text, font_size=24, color=accent)
        subtitle.next_to(title, DOWN, buff=0.35)
        line = Line(LEFT * 3.2, RIGHT * 3.2, color=accent, stroke_width=3)
        line.next_to(subtitle, DOWN, buff=0.55)

        group = VGroup(title, subtitle, line)
        self.play(FadeIn(title, shift=UP), run_time=intro_time)
        self.play(Write(subtitle), Create(line), run_time=build_time)
        if hold_time:
            self.wait(hold_time)
        self.play(FadeOut(group), run_time=outro_time)
