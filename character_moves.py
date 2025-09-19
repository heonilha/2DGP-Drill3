from pico2d import *

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')


def move_rectangle():
    print("move_rectangle")
    pass

def move_triangle():
    print("move_triangle")
    pass

def move_circle():
    print("move_circle")
    clear_canvas_now()
    character.draw_now(400,300)
    delay(0.1)
    pass

while(True):
    move_rectangle()
    move_triangle()
    move_circle()
close_canvas()