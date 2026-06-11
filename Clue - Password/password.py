from turtle import *
from math import *


def draw_triangle(side: float):
    for _ in range(3):
        forward(side)
        left(120)

def draw_bullet(length: float):
    forward(length)
    circle(length/3, 180, 20)
    forward(length)
    left(90)
    forward(length/3 * 2)

def draw_luma(length: float):
    for _ in range(5):
        draw_triangle(length)
        forward(length)
        right(72)

def draw_flower(radius: float, petal_count: int):
    circle(radius)
    interior_angle = (petal_count-2)*180//petal_count
    right(90-(180-interior_angle)//2)
    for _ in range(petal_count):
        circle((radius + radius) * sin(radians(360/petal_count/2)) / 2, 180, 20)
        right(interior_angle)

if __name__ == '__main__':
    length = 50
    draw_flower(25, 5)
    draw_luma(50)
    draw_bullet(50)
    mainloop()
