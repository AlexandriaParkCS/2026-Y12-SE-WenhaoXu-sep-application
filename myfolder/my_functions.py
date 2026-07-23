import pygame
class myfunctions:
    def insert_assets(list, screen):
        for item in list:
            item.draw(screen)

    def remove_buttons(button_list):
        for btn in button_list:
            btn.enabled = False
            btn.visible = False

    def show_buttons(button_list):
        for btn in button_list:
            btn.enabled = True
            btn.visible = True

    def remove_images(img_list):
        for img in img_list:
            img.visible = False

    def show_images(img_list):
        for img in img_list:
            img.visible = True

    def show_scene(scene_list, scene):
        for current_scene in scene_list:
            if current_scene == scene:
                current_scene.show()
            else:
                current_scene.hide()