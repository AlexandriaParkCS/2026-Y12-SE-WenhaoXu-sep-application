import pygame
class myfunctions:
    def show_background(bg_list, background):
        for bg in bg_list:
            if bg != background:
                bg.visible = False
            else:
                bg.visible = True