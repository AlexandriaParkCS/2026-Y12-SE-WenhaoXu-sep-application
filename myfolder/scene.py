from .my_functions import myfunctions

class Scene:
    def __init__(self, buttons_visible, buttons_invisible, images, background):
        self.buttons_visible = buttons_visible
        self.buttons_invisible = buttons_invisible
        self.images = images
        self.background = background

    def show(self):
        myfunctions.show_buttons(self.buttons_visible)
        myfunctions.enable_buttons(self.buttons_invisible)
        self.background.visible = True

    def hide(self):
        myfunctions.remove_buttons(self.buttons_visible)
        myfunctions.remove_buttons(self.buttons_invisible)
        self.background.visible = False

    def get_button(self):
        return self.buttons
    
    def get_images(self):
        return self.images
    
    def get_background(self):
        return self.background






