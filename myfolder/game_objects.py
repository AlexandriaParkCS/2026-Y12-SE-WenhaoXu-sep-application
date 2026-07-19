import pygame
from .button import Button
from .image import Image

WIDTH, HEIGHT = 1280, 720
FPS = 60

# Fonts
default_font = pygame.font.Font(None, 50)
menu_font = pygame.font.SysFont("verdana", 40)

# Backgrounds [Order: width, height, x coord, y coord, image_path]
menu_bg = Image(WIDTH, HEIGHT, 0, 0, 'graphics/placeholder/SE Room1.png')
scene1_bg = Image(WIDTH, HEIGHT, 0, 0, 'graphics/placeholder/SE scene1 draft.png')
scene1_bg.visible = False

bg_list = [menu_bg, scene1_bg]

# Images (Same as background)

# Buttons [Order: width, height, x coord, y coord, text, colour, hovercolour]
MENUHEIGHT = 560
start_btn = Button(350, 150, 30, MENUHEIGHT, "Start", "dodgerblue", "dodgerblue3", menu_font)
options_btn = Button(350, 150, 400, MENUHEIGHT, "Options", "dodgerblue", "dodgerblue3", menu_font)
quit_btn = Button(350, 150, 770, MENUHEIGHT, "Quit", "dodgerblue", "dodgerblue3", menu_font)

menu_buttons = [start_btn, options_btn, quit_btn]