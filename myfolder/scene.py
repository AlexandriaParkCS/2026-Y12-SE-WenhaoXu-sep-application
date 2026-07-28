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
        myfunctions.show_images(self.images)
        self.background.visible = True

    def hide(self):
        myfunctions.remove_buttons(self.buttons_visible)
        myfunctions.remove_buttons(self.buttons_invisible)
        myfunctions.remove_texts(self.texts)
        myfunctions.remove_images(self.images)
        self.background.visible = False





