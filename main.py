import pygame

pygame.init()

WIDTH, HEIGHT = 640, 640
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

# Image
test_bg = pygame.image.load('graphics/placeholder/SE Room1.png')

def drawScreen():
    screen.fill(WHITE)
    pygame.display.update()    

def main():
    clock = pygame.time.Clock()
    drawScreen()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    
        screen.blit(test_bg, (0,0))
        pygame.display.update()
        clock.tick(FPS)
    
    pygame.quit()

if __name__ == "__main__": # Ensures that no other file can call the function
    main()