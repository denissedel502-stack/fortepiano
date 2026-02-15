from pygame import*
from settings import WINDOW_WIDTH, WINDOW_HEIGHT, WHITE
from keys import create_key_rects, draw_keys

pressed = set()
key_rects = create_key_rects(7)

init()
screen = display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
running = True
while running:
    screen.fill(WHITE)
    draw_keys(screen, key_rects, pressed)
    display.update()
    for e in event.get():
        if e.type == QUIT:
            running = False


