import pygame

class Button:
    def __init__(self, width, height, xcor, ycor, text, colour, hover_colour, font): #addfont
        self.rect = pygame.Rect(xcor, ycor, width, height) # create rectangle at x, y coordinates
        self.colour = colour
        self.hover_colour = hover_colour
        self.text = text
        self.font = font
        self.visible = True
        self.enabled = True

    def draw(self, screen):
        if self.visible != True:
            return # If the visible flag is false, dont run the rest of the code below
        
        mouse_pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mouse_pos): # if mouse colliding with rectangle, change colour
            pygame.draw.rect(screen, self.hover_colour, self.rect)
        else:
            pygame.draw.rect(screen, self.colour, self.rect)

        if self.text:
            text_surface = self.font.render(self.text, True, "white")
            text_rect = text_surface.get_rect(center=self.rect.center)
            screen.blit(text_surface, text_rect)

    def activated(self, event):
        if self.enabled != True: # If the button is disabled, dont run rest of the code below
            return False
        return (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos))
    
class Button_Outline:
    def __init__(self, width, height, xcor, ycor, text, colour, hover_colour, font, outline_px): #addfont
        self.rect = pygame.Rect(xcor, ycor, width, height) # create rectangle at x, y coordinates
        self.colour = colour
        self.hover_colour = hover_colour
        self.text = text
        self.font = font
        self.width = outline_px
        self.visible = True
        self.enabled = True

    def draw(self, screen):
        if self.visible != True:
            return # If the visible flag is false, dont run the rest of the code below
        
        mouse_pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mouse_pos): # if mouse colliding with rectangle, change colour
            pygame.draw.rect(screen, self.hover_colour, self.rect, self.width)
        else:
            pygame.draw.rect(screen, self.colour, self.rect, self.width)

        if self.text:
            text_surface = self.font.render(self.text, True, "white")
            text_rect = text_surface.get_rect(center=self.rect.center)
            screen.blit(text_surface, text_rect)

    def activated(self, event):
        if self.enabled != True: # If the button is disabled, dont run rest of the code below
            return False
        return (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos))