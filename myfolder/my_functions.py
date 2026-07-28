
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

    def enable_buttons(button_list):
        for btn in button_list:
            btn.enabled = True

    def remove_images(img_list):
        for img in img_list:
            img.visible = False

    def show_images(img_list):
        for img in img_list:
            img.visible = True

    def show_texts(txt_list):
        for txt in txt_list:
            txt.visible = True

    def remove_texts(txt_list):
        for txt in txt_list:
            txt.visible = False

    def clear_screen(image_list, button_list, txt_list):
        myfunctions.remove_images(image_list)
        myfunctions.remove_buttons(button_list)
        myfunctions.remove_texts(txt_list)

    def change_scene(scene_list, scene):
        # Pull from the scene list, and the scene to be displayed.
        for current_scene in scene_list:
            if current_scene == scene:
                displayed_scene = current_scene
            else:
                current_scene.hide()
        # If multiple scenes have the same background, this makes sure it will show it anyways.
        displayed_scene.show()