import flet as ft
from src.model.usuario_model import Usuario



class DespesasView(ft.View):
    def __init__(self, pg: ft.Page):
        super().__init__()

        self.bgcolor ="#d5dce5"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        self.route = "/despesas"

        pg.window.width = 800
        pg.window.height = 550
        pg.title = "Tela de despesas"

        title = ft.Text(
            value="Despesas",
            size=25,
            color="#2995d4"
        )

        self.controls = [title]