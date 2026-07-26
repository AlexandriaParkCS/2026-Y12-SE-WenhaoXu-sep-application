from .my_functions import myfunctions

class Scene:
    def __init__(self, buttons_visible, buttons_invisible, texts, images, background):
        self.buttons_visible = buttons_visible
        self.buttons_invisible = buttons_invisible
        self.texts = texts
        self.images = images
        self.background = background

    def show(self):
        myfunctions.show_buttons(self.buttons_visible)
        myfunctions.enable_buttons(self.buttons_invisible)
        myfunctions.show_texts(self.texts)
        self.background.visible = True

    def hide(self):
        myfunctions.remove_buttons(self.buttons_visible)
        myfunctions.remove_buttons(self.buttons_invisible)
        myfunctions.remove_texts(self.texts)
        self.background.visible = False

    def get_button_visible(self):
        return self.buttons_visible
    
    def get_button_invisible(self):
        return self.buttons_invisible
    
    def get_images(self):
        return self.images
    
    def get_background(self):
        return self.background






