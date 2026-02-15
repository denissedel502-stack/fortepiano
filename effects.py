from pygame import draw , image , transform
from settings import BLACK

C_img = transform.scale(image.load('assets/images/notes/c.png'), (50, 50))
D_img = transform.scale(image.load('assets/images/notes/d.png'), (50, 50))
E_img = transform.scale(image.load('assets/images/notes/e.png'), (50, 50))

NOTE_IMAGES = {
    "C": C_img,
    "D": D_img,
    "E": E_img
}

FLYING_NOTES = []

def spawn_flying_notes(rect,note_name: str | None):
    if not note_name:
        return
    img = NOTE_IMAGES.get(note_name)
    if not img:
        return
    x = rect.centerx - img.get_width() // 2
    y = rect.y - img.get_height() - 10
    FLYING_NOTES.append({'img': img,'x': x,'y':y,'vy':-1})


def update_and_draw_flying_notes(screen):
    to_remove = []
    for n in FLYING_NOTES:
        n['y']+= n['vy']
        screen.blit(n['img'],(n['x'],n['y']))
        if n['y'] + n['img'].get_height() < 0:
            to_remove.append(n)
    for n in to_remove:
        FLYING_NOTES.remove(n)

def draw_key_effect(screen, rect, is_pressed=False):
    if not is_pressed:
        base_color = (220, 220, 220)
    else:
        base_color = (170, 220, 255)
    border_color = BLACK

    draw.rect(screen, base_color, rect, border_radius=8)
    draw.rect(screen, border_color, rect, 2, border_radius=8)

