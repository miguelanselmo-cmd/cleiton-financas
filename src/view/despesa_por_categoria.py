import flet as ft
from src.model.usuario_model import Usuario
from src.model.categoria_model import Categoria
from src.model.despesas_model import Despesa
from datetime import datetime



class VisualizardespesasView(ft.View):
    def __init__(self, pg: ft.Page):
        super().__init__() 

        self.pg = pg
        self.bgcolor ="#381E38"
        self.vertical_alignment = ft.MainAxisAlignment.START
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.usuario = pg.session.store.get("usuario_logado")

        self.route = "/visualizardespesas"

        pg.window.width = 1200
        pg.window.height = 600
        pg.title = "Tela de despesas"

        title = ft.Text(
            value="Todas as Despesas",
            size=25,
            color="#EDE8E2")