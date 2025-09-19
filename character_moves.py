from pico2d import *

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')


def move_up():
    pass


def move_right():
    pass


def move_down():
    pass


def move_left():
    pass


def move_rectangle():
    print("move_rectangle")
    move_up()
    move_right()
    move_down()
    move_left()
    pass

def move_triangle():
    print("move_triangle")
    pass

def move_circle():
    r=200
    print("move_circle")
    for degree in range(0, 360):
        x=400 + r * math.cos(math.radians(degree))
        y=300 + r * math.sin(math.radians(degree))
        clear_canvas_now()
        character.draw_now(x, y)
        delay(0.01)
    pass

while(True):
    move_rectangle()
    move_triangle()
    move_circle()
close_canvas()