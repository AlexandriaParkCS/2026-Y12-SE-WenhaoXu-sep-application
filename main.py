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

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if quit_btn.activated(event):
                running = False

            if start_btn.activated(event):
                for button in menu_buttons:
                    button.visible = False

                myfunctions.show_background(bg_list, scene1_bg)
                print("Game Started")

        menu_bg.draw(screen)
        scene1_bg.draw(screen)

        for button in menu_buttons:
            button.draw(screen)

        pygame.display.update()
        clock.tick(FPS)
    
    pygame.quit()

if __name__ == "__main__": # Ensures that no other file can call the function
    main()