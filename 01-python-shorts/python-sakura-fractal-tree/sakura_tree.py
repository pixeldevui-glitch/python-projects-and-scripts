"""
12-Line Recursive Sakura Blossom Tree in Python Turtle (@pixeldev-UI)
Run: python sakura_tree.py
"""
import random
import turtle


def sakura(length: float, t: turtle.Turtle) -> None:
    if length < 10:
        t.dot(random.choice([7, 9, 11]), random.choice(["#f472b6", "#f9a8d4", "#fbcfe8"]))
        return
    t.pensize(max(1.5, length / 12))
    t.pencolor("#9a6b4c" if length > 35 else "#d69e8e")
    t.forward(length)
    t.right(22)
    sakura(length * 0.74, t)
    t.left(44)
    sakura(length * 0.74, t)
    t.right(22)
    t.backward(length)


if __name__ == "__main__":
    screen = turtle.Screen()
    screen.bgcolor("#080510")
    screen.title("Python Recursive Sakura Tree")
    pen = turtle.Turtle()
    pen.speed(0)
    pen.left(90)
    pen.penup()
    pen.goto(0, -240)
    pen.pendown()
    sakura(105, pen)
    pen.hideturtle()
    screen.mainloop()
