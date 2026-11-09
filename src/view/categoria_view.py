import flet as ft
from src.model.usuario_model import Usuario


class CategoriaView(ft.View):
    def __init__(self,pg:ft.Page):
        super().__init__()


        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        self.route = "/login"
        
        pg.window.width = 800
        pg.window.height = 550
        pg.title = "Tela de login"

        title = ft.Text(value="Categorias",
                                size=25,
                                color="#2995d4")

        self.controls = [title]