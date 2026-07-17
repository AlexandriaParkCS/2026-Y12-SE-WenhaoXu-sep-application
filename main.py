import pygame
from button import Button

pygame.init()

WIDTH, HEIGHT = 1280, 640
WHITE = (255, 255, 255)
FPS = 60

# Screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Fire Safety Education Game")

# Red Square
test_surface = pygame.Surface((100, 100))
test_surface.fill("Red")

# Font
test_font = pygame.font.Font(None, 50)
font = pygame.font.SysFont("verdana", 40)

# Image
test_bg = pygame.image.load('graphics/placeholder/SE Room1.png')
test_bg = pygame.transform.smoothscale(test_bg, (WIDTH, HEIGHT)) # Resized

# Buttons [Order: width, height, x coord, y coord, text, colour, hovercolour]
test_button = Button(100, 100, 300, 200, "Yo", "dodgerblue", "dodgerblue3", font)

def main():
    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if test_button.activated(event):
                print("Test Button Clicked")
    
        screen.blit(test_bg, (0,0))
        test_button.create(screen)
        pygame.display.update()
        clock.tick(FPS)
    
    pygame.quit()

if __name__ == "__main__": # Ensures that no other file can call the function
    main()