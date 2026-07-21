import pygame
class myfunctions:
    def show_background(bg_list, background):
        for bg in bg_list:
            if bg != background:
                bg.visible = False
            else:
                bg.visible = True
    
    def insert_assets(list, screen):
        for item in list:
            item.draw(screen)

    def remove_buttons(button_list):
        for btn in button_list:
            btn.enabled = False
            btn.visible = False
    
    def scenekey(scene):
        if scene == True:
            return True