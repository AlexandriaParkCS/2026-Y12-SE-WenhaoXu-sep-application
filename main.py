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
    myfunctions.change_scene(Scene_List, MenuScene) # Initial Scene

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                print("Quit (Window)")
                running = False
            
            if quit_btn.activated(event):
                print("Quit")
                running = False

            if start_btn.activated(event):
                myfunctions.change_scene(Scene_List, GameInstructions)

            if game_instructions_btn.activated(event):
                myfunctions.change_scene(Scene_List, Scene1)
                print("Game Started")

            if s1_map_btn.activated(event):
                myfunctions.change_scene(Scene_List, Scene1_Map)
                print("Map")

            if map_exit_btn.activated(event):
                myfunctions.change_scene(Scene_List, Scene1)

            if s1_door_btn.activated(event):
                myfunctions.change_scene(Scene_List, Scene1_Query)
                print("Door")

            if s1q_exit_btn.activated(event):
                myfunctions.change_scene(Scene_List, Scene1)

            if s1q_option1.activated(event):
                myfunctions.change_scene(Scene_List, Scene1_Fail)

            if s1_fail_btn.activated(event):
                myfunctions.change_scene(Scene_List, Scene1)

            if s1q_option2.activated(event):
                myfunctions.change_scene(Scene_List, Scene2)

            if s2_infophamp_btn.activated(event):
                myfunctions.change_scene(Scene_List, Scene2_Info)

            if s2_info_exit.activated(event):
                myfunctions.change_scene(Scene_List, Scene2)
            

        myfunctions.insert_assets(bg_list, screen)
        myfunctions.insert_assets(img_list, screen)
        myfunctions.insert_assets(btn_list, screen)
        myfunctions.insert_assets(txt_list, screen)
        
        pygame.display.update()
        clock.tick(FPS)
    
    pygame.quit()

if __name__ == "__main__": # Ensures that no other file can call the function
    main()