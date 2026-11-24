import flet as ft
from src.model.usuario_model import Usuario
from src.model.categoria_model import Categoria
from src.model.despesas_model import Despesa
from datetime import datetime



class DespesasPorCategoriaView(ft.View):
    def __init__(self, pg: ft.Page):
        super().__init__() 

        self.pg = pg
        self.bgcolor ="#381E38"
        self.vertical_alignment = ft.MainAxisAlignment.START
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.usuario = pg.session.store.get("usuario_logado")
        self.lista_despesas = []

        self.route = "/despesasporcategoria"

        pg.window.width = 1200
        pg.window.height = 600
        pg.title = "Tela de despesas por categoria"

        title = ft.Text(
            value="Todas as Despesas por Categoria",
            size=25,
            color="#EDE8E2")

        opcoes_categoria = []
        categorias = Categoria().pegar(self.usuario)

        for categoria in categorias:
                    opcao = ft.DropdownOption(key=categoria.get("id_categoria"),text=categoria.get("tipo"))
                    opcoes_categoria.append(opcao)
        
        self.campo_categoria = ft.Dropdown(options=opcoes_categoria,
                                            label="Categoria",
                                            width=250,
                                            color="#EDE8E2",
                                            label_style=ft.TextStyle(color="#EDE8E2"),
                                            border_color="#EDE8E2",
                                            focused_border_color="#B5945B",
                                            bgcolor="#EDE8E2",
                                            on_select=self.atualizar_lista_despesas)
        
        
        
        self.tabela_despesas = ft.DataTable(heading_row_color="#261326",
                                               border_radius=120,#cor de fundo das colunas  
                                    heading_text_style=ft.TextStyle(color="#EDE8E2",  #cor do texto das colunas
                                                                    weight=ft.FontWeight.BOLD),
                                    columns=[ft.DataColumn(label="ID DESPESA"),
                                            ft.DataColumn(label="CATEGORIA"),
                                            ft.DataColumn(label="LOGIN"),
                                            ft.DataColumn(label="DATA"),
                                            ft.DataColumn(label="HORA"),
                                            ft.DataColumn(label="DESCRIÇÃO"),
                                            ft.DataColumn(label="VALOR"),
                                            ft.DataColumn(label="RETIRAR DESPESA")],
                                            rows=self.lista_despesas)
        self.atualizar_lista_despesas()
        
        self.controls = [title,
                        self.tabela_despesas,
                        self.campo_categoria]

    def atualizar_lista_despesas(self):
            self.lista_despesas.clear()
            despesas = Despesa().pegar_por_categoria(self.usuario)
            for despesa in despesas:
                linha = ft.DataRow(cells=[ft.DataCell(ft.Text(str(despesa.get("id_despesa")),color="#EDE8E2", weight=ft.FontWeight.W_400)),
                                          ft.DataCell(ft.Text(str(despesa.get("tipo")),color="#EDE8E2", weight=ft.FontWeight.W_400)),
                                          ft.DataCell(ft.Text(str(despesa.get("login")),color="#EDE8E2", weight=ft.FontWeight.W_400)),
                                          ft.DataCell(ft.Text(str(despesa.get("data")),color="#EDE8E2", weight=ft.FontWeight.W_400)),
                                          ft.DataCell(ft.Text(str(despesa.get("hora")),color="#EDE8E2", weight=ft.FontWeight.W_400)),
                                          ft.DataCell(ft.Text(str(despesa.get("descricao")),color="#EDE8E2", weight=ft.FontWeight.W_400)),
                                          ft.DataCell(ft.Text(str(despesa.get("valor")),color="#EDE8E2", weight=ft.FontWeight.W_400)),
                                          ft.DataCell(ft.IconButton(icon=ft.Icons.DELETE,
                                                                    key=despesa.get("id_despesa"),
                                                                    on_click=self.excluir_despesa))])
                self.lista_despesas.append(linha)
            self.pg.update()
                
    def excluir_despesa(self, botao):
        id_despesa = botao.control.key
        Despesa().excluir(id_despesa)
        self.atualizar_lista_despesas()