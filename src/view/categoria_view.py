import flet as ft
from src.model.usuario_model import Usuario




class CategoriaView(ft.View):
    def __init__(self, pg: ft.Page):
        super().__init__()

        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        self.route = "/categoria"

        pg.window.width = 800
        pg.window.height = 550
        pg.title = "Tela de categorias"

        title = ft.Text(
            value="Escolha uma categoria",
            size=25,
            color="#2995d4"
        )

        subtitulo = ft.Text(
            value="Selecione uma das opções abaixo:",
            size=15,
            color="#a6b0b2"
        )

        self.categoria_selecionada = None

        btn_categoria1 = ft.Button(
            content="Transporte",
            width=300,
            color="#2995d4",
            on_click=lambda e: self.selecionar_categoria("Transporte")
        )

        btn_categoria2 = ft.Button(
            content="Alimentação",
            width=300,
            color="#2995d4",
            on_click=lambda e: self.selecionar_categoria("Alimentação")
        )

        btn_categoria3 = ft.Button(
            content="Lazer",
            width=300,
            color="#2995d4",
            on_click=lambda e: self.selecionar_categoria("Lazer")
        )

        btn_categoria4 = ft.Button(
            content="Saúde",
            width=300,
            color="#2995d4",
            on_click=lambda e: self.selecionar_categoria("Saúde")
        )

        btn_despesas = ft.Button(
            content="Despesas",
            width=300,
            color="#ffffff",
            bgcolor="#2995d4",
            on_click=self.ir_para_despesa
        )

        self.controls = [
            title,
            subtitulo,
            btn_categoria1,
            btn_categoria2,
            btn_categoria3,
            btn_categoria4,
            btn_despesas
        ]

    def selecionar_categoria(self, categoria):
        self.categoria_selecionada = categoria

        self.page.show_dialog(
            ft.SnackBar(
                content=f"{categoria} selecionada!",
                bgcolor="#12a102"
            )
        )

    async def ir_para_despesa(self, e):
        if self.categoria_selecionada is None:
            self.page.show_dialog(
                ft.SnackBar(
                    content="Selecione uma categoria para continuar!",
                    bgcolor="#dfaccb"
                )
            )
            return

        await self.page.push_route("/despesas")
