from .my_functions import myfunctions

class Scene:
    def __init__(self, buttons, images, background):
        self.buttons = buttons
        self.images = images
        self.background = background

    def show(self):
        myfunctions.show_buttons(self.buttons)
        self.background.visible = True

    def hide(self):
        myfunctions.remove_buttons(self.buttons)
        self.background.visible = False

    def get_button(self):
        return self.buttons
    
    def get_images(self):
        return self.images
    
    def get_background(self):
        return self.background






