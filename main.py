from manim import *

class DrawCircle(Scene):
  def construct(self):
    circle = Circle()                      # create a circle
    circle.set_fill(PINK, opacity=0.5)     # set color and transparency
    self.play(Create(circle))              # animate it
    self.wait(1)