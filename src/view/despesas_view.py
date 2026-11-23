import flet as ft
from src.model.usuario_model import Usuario



class DespesasView(ft.View):
    def __init__(self, pg: ft.Page):
        super().__init__() 

        self.pg = pg
        self.bgcolor ="#381E38"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        self.route = "/despesas"

        pg.window.width = 800
        pg.window.height = 550
        pg.title = "Tela de despesas"

        title = ft.Text(
            value="Despesas",
            size=25,
            color="#EDE8E2"
        )

        campo_descricao = ft.TextField(label="Descrição")
        campo_valor = ft.TextField(label="Valor")
        campo_data = ft.TextField(label="Data")
        campo_categoria = ft.Dropdown()

        self.controls = [title,
                         campo_descricao,
                         campo_valor,
                         campo_data,
                         campo_categoria]