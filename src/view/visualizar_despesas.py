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
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.usuario = pg.session.store.get("usuario_logado")

        self.route = "/despesas"

        pg.window.width = 800
        pg.window.height = 550
        pg.title = "Tela de despesas"

        title = ft.Text(
            value="Todas as Despesas",
            size=25,
            color="#EDE8E2")
        
        lista_despesas = []

        #pegar as despesas usando o model
        #percorrer as despesas e criar a lista despesas

        tabela_despesas = ft.DataTable(columns=[ft.DataColumn(label="ID DESPESA"),
                                                ft.DataColumn(label="DESCRIÇÃO"),
                                                ft.DataColumn(label="VALOR"),
                                                ft.DataColumn(label="CATEGORIA"),
                                                ft.DataColumn(label="DATA"),
                                                ft.DataColumn(label="HORA")],
                                                rows=[ft.DataRow])

