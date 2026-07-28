import pygame
WIDTH, HEIGHT = 1280, 720
# Screen
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Fire Safety Education Game")

from myfolder.my_functions import myfunctions
from myfolder.game_objects import *

def main():
    clock = pygame.time.Clock()
    myfunctions.remove_buttons(btn_list)
    myfunctions.change_scene(Scene_List, MenuScene) # Initial Scene

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if quit_btn.activated(event):
                running = False

            if start_btn.activated(event):
                myfunctions.clear_screen(img_list, btn_list, txt_list)
                game_instructions_bg.visible = True
                myfunctions.show_buttons([game_instructions_btn])

            if game_instructions_btn.activated(event):
                myfunctions.change_scene(Scene_List, Scene1)
                print("Game Started")

            if s1_door_btn.activated(event):
                print("Door")
            
            if s1_map_btn.activated(event):
                print("Map")
                myfunctions.show_buttons([map_exit_btn])
                myfunctions.remove_texts(txt_list)
                s1_fire_escape_plan.visible = True

            if map_exit_btn.activated(event):
                myfunctions.change_scene(Scene_List, Scene1)

        myfunctions.insert_assets(bg_list, screen)
        myfunctions.insert_assets(img_list, screen)
        myfunctions.insert_assets(btn_list, screen)
        myfunctions.insert_assets(txt_list, screen)
        
        pygame.display.update()
        clock.tick(FPS)
    
    pygame.quit()

if __name__ == "__main__": # Ensures that no other file can call the function
    main()