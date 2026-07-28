import pygame
from .button import Button
from .image import Image
from .scene import Scene
from .texts import Text

WIDTH, HEIGHT = 1280, 720
FPS = 60

# Fonts
default_font = pygame.font.Font(None, 50)
menu_font = pygame.font.SysFont("verdana", 40)
title_font = pygame.font.SysFont("verdana", 90)

# Texts [Order: text, font, x coord, y coord, colour]
title_1 = Text("Fire Safety Education", title_font, 50, 50, "White")
scene1_title = Text("Scenario 1: Apartment", menu_font, 300, 50, "black")
scene1_body = Text("Hello2", menu_font, 300, 90, "black")

menu_text = [title_1]
instruction_txts = []
scene1_text = [scene1_title, scene1_body]
scene1_map_text = []

txt_list = [title_1, scene1_title]

# Backgrounds [Order: width, height, x coord, y coord, image_path]
menu_bg = Image(WIDTH, HEIGHT, 0, 0, 'graphics/FS_TitleScreen.png')
scene1_bg = Image(WIDTH, HEIGHT, 0, 0, 'graphics/living_room.jpg')
scene1_bg.visible = False

bg_list = [menu_bg, scene1_bg]

# Images (Same as background)
s1_fire_escape_plan = Image(1190, 360, 45, 150, 'graphics/fire_escape_plan1.png')
s1_fire_escape_plan.visible = False

game_instructions_bg = Image(WIDTH, HEIGHT, 0, 0, 'graphics/transparent_bg.png')
game_instructions_bg.visible = False

img_list = [game_instructions_bg, s1_fire_escape_plan]

# Buttons [Order: width, height, x coord, y coord, text, colour, hovercolour]
# Menu buttons
MENUHEIGHT = 540
start_btn = Button(386, 150, 31, MENUHEIGHT, "Start", "firebrick3", "firebrick", menu_font)
options_btn = Button(386, 150, 447, MENUHEIGHT, "Options", "firebrick3", "firebrick", menu_font)
quit_btn = Button(386, 150, 863, MENUHEIGHT, "Quit", "firebrick3", "firebrick", menu_font)
menu_buttons = [start_btn, options_btn, quit_btn]
# Game instruction button
game_instructions_btn = Button(300, 150, 490, 420, "Begin Game", "dodgerblue", "dodgerblue3", menu_font)
# Scene 1 Buttons
s1_door_btn = Button(200, 395, 100, 100, "", "red", "red3", menu_font)
s1_map_btn = Button(100, 100, 325, 165, "", "red", "red3", menu_font)
scene1_buttons = [s1_door_btn, s1_map_btn]
# Map Buttons
map_exit_btn = Button(100, 100, 0, 0, "X", "red", "red3", menu_font)
scene1_map_buttons = [map_exit_btn]
# ALL BUTTONS
btn_list = [start_btn, options_btn, quit_btn, game_instructions_btn, s1_door_btn, s1_map_btn, map_exit_btn]

# Scene [Order: buttons_visible, buttons_invisible, texts, images, background]

MenuScene = Scene(menu_buttons, [], menu_text, [], menu_bg)
GameInstructions = Scene([game_instructions_btn], [], instruction_txts, [], game_instructions_bg)
Scene1 = Scene([], scene1_buttons, scene1_text, [], scene1_bg)
Scene1_Map = Scene(scene1_map_buttons, [], [], [], s1_fire_escape_plan)

Scene_List = [MenuScene, GameInstructions, Scene1, Scene1_Map]