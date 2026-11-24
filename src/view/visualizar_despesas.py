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

        pg.window.width = 800
        pg.window.height = 600
        pg.title = "Tela de despesas"

        title = ft.Text(
            value="Todas as Despesas",
            size=25,
            color="#EDE8E2")
        
        lista_despesas = []

        #pegar as despesas usando o model
        #percorrer as despesas e criar a lista despesas

        tabela_despesas = ft.DataTable(heading_row_color="#261326",
                                       border_radius=120,#cor de fundo das colunas  
                            heading_text_style=ft.TextStyle(color="#EDE8E2",  #cor do texto das colunas
                                                            weight=ft.FontWeight.BOLD),
                            columns=[ft.DataColumn(label="ID DESPESA"),
                                    ft.DataColumn(label="CATEGORIA"),
                                    ft.DataColumn(label="LOGIN"),
                                    ft.DataColumn(label="DATA"),
                                    ft.DataColumn(label="HORA"),
                                    ft.DataColumn(label="DESCRIÇÃO"),
                                    ft.DataColumn(label="VALOR")],
                                    rows=lista_despesas)
        self.atualizar_lista_despesas

        self.controls = [title,
                         tabela_despesas]


    def atualizar_lista_despesas(self):
        despesas = Despesa().pegar(self.usuario)
        for despesa in despesas:
            linha = ft.DataRow(cells=[ft.DataCell(ft.Text(despesa.get("id_despesa"))),
                                      ft.DataCell(ft.Text(despesa.get("id_categoria"))),
                                      ft.DataCell(ft.Text(despesa.get("login"))),
                                      ft.DataCell(ft.Text(despesa.get("data"))),
                                      ft.DataCell(ft.Text(despesa.get("hora"))),
                                      ft.DataCell(ft.Text(despesa.get("descricao"))),
                                      ft.DataCell(ft.Text(despesa.get("valor"))),])
            
            self.atualizar_lista_despesas.append(linha)