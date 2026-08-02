import pygame
from .button import Button, Button_Outline
from .image import Image
from .scene import Scene
from .texts import Text

WIDTH, HEIGHT = 1280, 720
FPS = 60

# Fonts
default_font = pygame.font.Font(None, 50)

def verdana_font(font_size):
    return pygame.font.SysFont("verdana", font_size)

menu_font = pygame.font.SysFont("verdana", 40)
title_font = pygame.font.SysFont("verdana", 90)

# Texts [Order: text, font, x coord, y coord, colour]
game_title = "Fire Safety Education" # Just incase the game name changes
title_1 = Text(f"Fire {game_title}", title_font, 50, 50, "White")
menu_text = [title_1]

instruction1 = Text(f"Welcome to {game_title}", menu_font, 100, 65, "black")
instruction2 = Text("You will be presented a series of scenarios", menu_font, 100, 115, "black")
instruction3 = Text("Aim to make the best decisions!", menu_font, 100, 165, "black")
instruction_txts = [instruction1, instruction2, instruction3]

scene1_title = Text("Scenario 1: Apartment", menu_font, 310, 50, "black")
scene1_body = Text("The fire alarm has rang. Check out the fire escape map!", verdana_font(30) , 310, 90, "black")
scene1_text = [scene1_title, scene1_body]

map_txt1 = Text("What does this suggest?", menu_font, 130, 30, "black")
scene1_map_text = [map_txt1]

s1_query = Text("What should you do?", menu_font, 120, 65, "black")
scene1_query_txts = [s1_query]

s1_fail = Text("This is not a good idea. You should always evacuate just in case it is real.", verdana_font(30), 120, 65, "black")
s1_fail_txts = [s1_fail]

scene2_title = Text("Scenario 2: The kitchen fire", menu_font, 310, 50, "black")
scene2_body = Text("While you were cooking, a grease fire started!", menu_font, 310, 100, "black")
scene2_body2 = Text("What should you do?", menu_font, 310, 150,"black")
scene2_texts = [scene2_title, scene2_body, scene2_body2]

s2_info_text1 = Text("Here's an extract from NSW Fire and Rescue", menu_font, 150, 50, "black")
s2_info_text2 = Text("Given this information, what should you do?", menu_font, 150, 90, "black")
s2_info_txts = [s2_info_text1, s2_info_text2]

txt_list = [title_1, instruction1, instruction2, instruction3, scene1_title, scene1_body, map_txt1, s1_query, s1_fail, scene2_body, scene2_title, scene2_body2, s2_info_text1, s2_info_text2] 

# Backgrounds [Order: width, height, x coord, y coord, image_path]
menu_bg = Image(WIDTH, HEIGHT, 0, 0, 'graphics/FS_TitleScreen.png')
scene1_bg = Image(WIDTH, HEIGHT, 0, 0, 'graphics/living_room.jpg')
scene2_bg = Image(WIDTH, HEIGHT, 0, 0, 'graphics/kitchen_scene2_ver2.jpg')

bg_list = [menu_bg, scene1_bg, scene2_bg]

# Images (Same as background)
s1_fire_escape_plan = Image(1190, 360, 45, 150, 'graphics/fire_escape_plan1.png')
game_instructions_bg = Image(WIDTH, HEIGHT, 0, 0, 'graphics/transparent_bg.png')
s2_information_sheet = Image(920, 265, 100, 100, 'graphics/Scene2Information.png')

img_list = [game_instructions_bg, s1_fire_escape_plan, s2_information_sheet]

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
s1_door_btn = Button_Outline(200, 400, 100, 100, "", "lightgoldenrod1", "red3", verdana_font(20), 3)
s1_map_btn = Button_Outline(100, 85, 325, 165, "Map", "lightgoldenrod1", "red3", verdana_font(20), 3)
scene1_buttons = [s1_door_btn, s1_map_btn]
# Map Buttons
map_exit_btn = Button(100, 100, 0, 0, "X", "red", "red3", menu_font)
# S1 Query Buttons
s1q_option1 = Button(896, 100, 192, 420, "Stay inside your apartment, theres probably no fire alarm.", "dodgerblue", "dodgerblue3", verdana_font(20))
s1q_option2 = Button(896, 100, 192, 540, "Open the door and follow the map's instructions", "dodgerblue", "dodgerblue3", verdana_font(20))
s1q_exit_btn = Button(100, 100, 0, 0, "X", "red", "red3", menu_font)
s1_query_buttons = [s1q_option1, s1q_option2, s1q_exit_btn]
# S1 Fail
s1_fail_btn = Button(300, 150, 490, 420, "Got It!", "dodgerblue", "dodgerblue3", menu_font)
# Scene 2 Buttons
s2_infophamp_btn = Button_Outline(100, 100, 80, 150, "Info", "lightgoldenrod1", "red3", verdana_font(20), 3)
scene2_buttons = [s2_infophamp_btn]
# S2 Info
s2_info_exit = Button(100, 100, 0, 0, "X", "red", "red3", menu_font)

# ALL BUTTONS
btn_list = [start_btn, options_btn, quit_btn, game_instructions_btn, s1_door_btn, s1_map_btn, map_exit_btn, s1q_option1, s1q_option2, s1q_exit_btn, s1_fail_btn, s2_infophamp_btn, s2_info_exit]

# Scene [Order: buttons_visible, buttons_invisible, texts, images, background]

MenuScene = Scene(menu_buttons, [], menu_text, [], menu_bg)
GameInstructions = Scene([game_instructions_btn], [], instruction_txts, [game_instructions_bg], menu_bg)
Scene1 = Scene(scene1_buttons, [], scene1_text, [], scene1_bg)
Scene1_Map = Scene([map_exit_btn], [], scene1_map_text, [s1_fire_escape_plan], scene1_bg)
Scene1_Query = Scene(s1_query_buttons, [], scene1_query_txts, [game_instructions_bg], scene1_bg)
Scene1_Fail = Scene([s1_fail_btn], [], s1_fail_txts, [game_instructions_bg], scene1_bg)
Scene2 = Scene(scene2_buttons, [], scene2_texts, [], scene2_bg)
Scene2_Info = Scene([s2_info_exit], [], s2_info_txts, [s2_information_sheet], scene2_bg)

Scene_List = [MenuScene, GameInstructions, Scene1, Scene1_Map, Scene1_Query, Scene2, Scene1_Fail, Scene2_Info]