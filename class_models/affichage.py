from item import Item

class Affichage:
    def display_vue(self, fonction):
        pass

    def show_error(self, error : str):
        pass

    def create_info_box(self, titre : str, info : str, box_color : str, text_color : str):
        pass #Panel

    def create_select_box(self, titre : str, items : list[Item], index : int, box_color : str, text_color : str, hover_color : str):
        pass #Panel