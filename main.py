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
    scene1 = False
    scene1_map = False

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if quit_btn.activated(event):
                running = False

            if start_btn.activated(event):
                scene1 = True
                myfunctions.remove_buttons(menu_buttons)
                myfunctions.show_background(bg_list, scene1_bg)
                print("Game Started")

            if s1_door_btn.activated(event):
                print("Door")
            
            if s1_map_btn.activated(event):
                scene1_map = True
                myfunctions.remove_buttons(scene1_buttons)
                myfunctions.show_background(bg_list, s1_fire_escape_plan)

            if map_exit_btn.activated(event):
                scene1 = True
                map_exit_btn.visible = False
                map_exit_btn.enabled = False
                myfunctions.show_background(bg_list, scene1_bg)

        myfunctions.insert_assets(bg_list, screen)
        myfunctions.insert_assets(menu_buttons, screen)
        if scene1: myfunctions.insert_assets(scene1_buttons, screen)
        if scene1_map: map_exit_btn.draw(screen)
        
        pygame.display.update()
        clock.tick(FPS)
    
    pygame.quit()

if __name__ == "__main__": # Ensures that no other file can call the function
    main()