import pygame
from .button import Button
from .image import Image
from .scene import Scene

WIDTH, HEIGHT = 1280, 720
FPS = 60

# Fonts
default_font = pygame.font.Font(None, 50)
menu_font = pygame.font.SysFont("verdana", 40)

# Backgrounds [Order: width, height, x coord, y coord, image_path]
menu_bg = Image(WIDTH, HEIGHT, 0, 0, 'graphics/placeholder/SE Room1.png')
scene1_bg = Image(WIDTH, HEIGHT, 0, 0, 'graphics/placeholder/SE scene1 draft.png')
scene1_bg.visible = False
s1_fire_escape_plan = Image(WIDTH, HEIGHT, 0, 0, 'graphics/placeholder/SE_fire_escape_plan.png')
s1_fire_escape_plan.visible = False

bg_list = [menu_bg, scene1_bg, s1_fire_escape_plan]

# Images (Same as background)

# Buttons [Order: width, height, x coord, y coord, text, colour, hovercolour]
MENUHEIGHT = 560
start_btn = Button(350, 150, 30, MENUHEIGHT, "Start", "dodgerblue", "dodgerblue3", menu_font)
options_btn = Button(350, 150, 400, MENUHEIGHT, "Options", "dodgerblue", "dodgerblue3", menu_font)
quit_btn = Button(350, 150, 770, MENUHEIGHT, "Quit", "dodgerblue", "dodgerblue3", menu_font)

menu_buttons = [start_btn, options_btn, quit_btn]

s1_door_btn = Button(100, 100, 30, 560, "", "red", "red3", menu_font)
s1_map_btn = Button(100, 100, 700, 560, "", "red", "red3", menu_font)

scene1_buttons = [s1_door_btn, s1_map_btn]

map_exit_btn = Button(100, 100, 0, 0, "X", "red", "red3", menu_font)

scene1_map_buttons = [map_exit_btn]

btn_list = [start_btn, options_btn, quit_btn, s1_door_btn, s1_map_btn, map_exit_btn]
# Scene

MenuScene = Scene(menu_buttons, [], menu_bg)
Scene1 = Scene(scene1_buttons, [], scene1_bg)
Scene1_Map = Scene(scene1_map_buttons, [], s1_fire_escape_plan)

Scene_List = [MenuScene, Scene1, Scene1_Map]