import pygame

pygame.init()

WIDTH, HEIGHT = 640, 640
WHITE = (255, 255, 255)
FPS = 60

screen = pygame.display.set_mode((640, 640))
pygame.display.set_caption("Fire Safety Education Game")

def drawScreen():
    screen.fill(WHITE)
    pygame.display.update()    

def main():
    clock = pygame.time.Clock()
    running = True
    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    
        drawScreen()
    
    pygame.quit()

if __name__ == "__main__": # Ensures that no other file can call the function
    main()