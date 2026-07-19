import pygame
from button import Button
from image import Image

pygame.init()

WIDTH, HEIGHT = 1280, 720
FPS = 60

# Screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Fire Safety Education Game")

# Red Square
test_surface = pygame.Surface((100, 100))
test_surface.fill("Red")

# Font
default_font = pygame.font.Font(None, 50)
menu_font = pygame.font.SysFont("verdana", 40)

# Backgrounds [Order: width, height, x coord, y coord, image_path]
menu_bg = Image(WIDTH, HEIGHT, 0, 0, 'graphics/placeholder/SE Room1.png')
scene1_bg = Image(WIDTH, HEIGHT, 0, 0, 'graphics/placeholder/SE scene1 draft.png')
scene1_bg.visible = False

backgrounds = [menu_bg, scene1_bg]

# Image (Same as background)

# Buttons [Order: width, height, x coord, y coord, text, colour, hovercolour]
MENUHEIGHT = 560
start_btn = Button(350, 150, 30, MENUHEIGHT, "Start", "dodgerblue", "dodgerblue3", menu_font)
options_btn = Button(350, 150, 400, MENUHEIGHT, "Options", "dodgerblue", "dodgerblue3", menu_font)
quit_btn = Button(350, 150, 770, MENUHEIGHT, "Quit", "dodgerblue", "dodgerblue3", menu_font)

menu_buttons = [start_btn, options_btn, quit_btn]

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

                for bg in backgrounds:
                    if bg != scene1_bg:
                        bg.visible = False
                    else:
                        bg.visible = True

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