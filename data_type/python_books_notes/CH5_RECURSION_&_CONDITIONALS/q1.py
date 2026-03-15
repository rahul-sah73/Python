

import turtle

def koch(t, length):
    """Draw a Koch curve with given length using turtle t."""
    if length < 3:   # base case (straight line)
        t.forward(length)
    else:
        # recursive case
        koch(t, length / 3)
        t.left(60)
        koch(t, length / 3)
        t.right(120)
        koch(t, length / 3)
        t.left(60)
        koch(t, length / 3)

def move(t , length):
    t.pu()
    t.fd(length)
    t.pd()


# Set up turtle
t = turtle.Turtle()
t.speed(0)  # fastest

# Draw Koch curve
move( t, -350)
koch(t, 700)

turtle.done()
