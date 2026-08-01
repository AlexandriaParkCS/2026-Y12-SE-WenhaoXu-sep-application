import pygame
import os
import sys

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

class Image:
    def __init__(self, width, height, xcor, ycor, image_path):
        self.image = pygame.image.load(resource_path(image_path)).convert_alpha()
        self.image = pygame.transform.smoothscale(self.image, (width, height))
        self.rect = pygame.Rect(xcor, ycor, width, height)
        self.visible = True

    def draw(self, screen):
        if self.visible != True:
            return # If the visible flag is false, dont run the rest of the code below
        screen.blit(self.image, self.rect)