from pico2d import *
import math

open_canvas()

character = load_image('character.png')

def draw_character(x: float, y: float):
    clear_canvas_now()
    character.draw_now(x, y)
    delay(0.01)

def move_top():
    for x in range(20, 780, 5):
        draw_character(x, 550)

def move_right():
    for y in range(550, 50, -5):
        draw_character(780, y)

def move_bottom():
    for x in range(780, 20, -5):
        draw_character(x, 50)

def move_left():
    for y in range(50, 550, 5):
        draw_character(20, y)

def move_rectangle():
    print("move_rectangle")
    move_top()
    move_right()
    move_bottom()
    move_left()

def move_diagonal_up():
    for i in range(0, 380, 5):
        draw_character(20 + i, 50 + i * 1.2)

def move_diagonal_down():
    for i in range(0, 380, 5):
        draw_character(400 + i, 500 - i * 1.2)

def move_triangle():
    print("move_triangle")
    move_bottom()
    move_diagonal_up()
    move_diagonal_down()

def move_circle():
    r = 200
    print("move_circle")
    for degree in range(0, 360, 2):
        x = 400 + r * math.cos(math.radians(degree))
        y = 300 + r * math.sin(math.radians(degree))
        draw_character(x, y)

while True:
    move_rectangle()
    move_triangle()
    move_circle()

close_canvas()

