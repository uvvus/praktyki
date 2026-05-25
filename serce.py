import turtle
import time

screen = turtle.Screen()
screen.setup(700,700)
screen.bgcolor("#FFFFFF")
screen.title("Serce")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.penup()
t.speed(0)

pixel_size = 20

frame1 = [
  "              ",
  "   RR   RR    ",
  "  RRRR RRRR   ",
  " RRRRRRRRRRR  ",
  "  RRRRRRRRR   ",
  "   RRRRRRR    ",
  "    RRRRR     ",
  "     RRR      ",
  "      R       ",
]
frame2 = [
  "             ",
  "  GG    GG   ",
  " GGGG  GGGG  ",
  "GGGGGGGGGGGG ",
  "GGGGGGGGGGGG ",
  " GGGGGGGGGG  ",
  "  GGGGGGGG   ",
  "   GGGGGG    ",
  "    GGGG     ",
  "     GG      ",
]

colors = {
  "R": "#FF0000",
  "G": "#F646B8",
}

def rysuj(frame):
  t.clear()
  start_x = -len(frame[0]) * pixel_size / 2
  start_y = len(frame) * pixel_size / 2
  for y, row in enumerate(frame):
    for x, char in enumerate(row):
      if char == " ":
            continue
      t.goto(start_x + x * pixel_size, start_y - y * pixel_size)
      t.fillcolor(colors[char])
      t.pencolor(colors[char])
      t.begin_fill()
      for _ in range(4):
        t.pendown()
        t.forward(pixel_size)
        t.right(90)
      t.end_fill()
      t.penup()

while True:
  rysuj(frame1)
  screen.update()
  time.sleep(0.35)
  rysuj(frame2)
  screen.update()
  time.sleep(0.35)