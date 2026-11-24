import flet as ft
from src.model.usuario_model import Usuario
from src.model.categoria_model import Categoria
from src.model.despesas_model import Despesa
from datetime import datetime



class DespesasView(ft.View):
    def __init__(self, pg: ft.Page):
        super().__init__() 

        self.pg = pg
        self.bgcolor ="#381E38"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.usuario = pg.session.store.get("usuario_logado")

        self.route = "/despesas"

        pg.window.width = 800
        pg.window.height = 600
        pg.title = "Tela de despesas"

        title = ft.Text(
            value="Despesas",
            size=25,
            color="#EDE8E2"
        )

        self.campo_descricao = ft.TextField(
            label="Descrição",
            width=250,
            color="#EDE8E2",
            label_style=ft.TextStyle(color="#EDE8E2"),
            border_color="#EDE8E2",
            focused_border_color="#B5945B"
        )
        self.campo_valor = ft.TextField(
            label="Valor",
            width=250,
            color="#EDE8E2",
            label_style=ft.TextStyle(color="#EDE8E2"),
            border_color="#EDE8E2",
            focused_border_color="#B5945B"
        )
        self.campo_data = ft.TextField(
            label="Data",
            width=250,
            color="#EDE8E2",
            label_style=ft.TextStyle(color="#EDE8E2"),
            border_color="#EDE8E2",
            focused_border_color="#B5945B"
        )

        self.campo_hora = ft.TextField(
            label="Hora",
            width=250,
            color="#EDE8E2",
            label_style=ft.TextStyle(color="#EDE8E2"),
            border_color="#EDE8E2",
            focused_border_color="#B5945B"
        )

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
            bgcolor="#EDE8E2"
        )

        btn_cadastrar = ft.Button(content="Cadastrar",
                                  on_click=self.cadastrar_despesa,
                                  width=200,
                                  bgcolor="#B5945B",
                                  color="#381E38")

        self.controls = [title,
                         self.campo_descricao,
                         self.campo_valor,
                         self.campo_data,
                         self.campo_hora,
                         self.campo_categoria,
                         btn_cadastrar]
        

    def cadastrar_despesa(self):
        #pega os valores dos campos
        descricao = self.campo_descricao.value
        valor = self.campo_valor.value
        data = self.campo_data.value
        hora = self.campo_hora.value
        id_categoria = self.campo_categoria.value
        #convertento o texto para data e hora
        data_convertida = datetime.strptime(data, "%d/%m/%Y").date()
        hora_convertida = datetime.strptime(hora, "%H:%M")

        #envia para o model para inserir para o banco de dados
        Despesa().adicionar(self.usuario,id_categoria,data_convertida,hora_convertida,descricao,valor)

