class Text:
    def __init__(self, text, font, xcor, ycor, colour):
        self.text = text
        self.font = font
        self.xcor = xcor
        self.ycor = ycor
        self.colour = colour
        self.visible = True

    def draw(self, screen):
        if self.visible == True:
            text_surface = self.font.render(self.text, True, self.colour)

            screen.blit(text_surface, (self.xcor, self.ycor))