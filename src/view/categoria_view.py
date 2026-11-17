import flet as ft
from src.model.usuario_model import Usuario
from src.model.categoria_model import Categoria


class CategoriaView(ft.View):
    def __init__(self, pg: ft.Page):
        super().__init__()

        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        self.route = "/categoria"

        pg.window.width = 800
        pg.window.height = 550
        pg.title = "Tela de categorias"

        self.categoria_selecionada = None

        title = ft.Text(
            value="Cadastrar Categoria",
            size=25,
            color="#2995d4"
        )

        self.escolher_categoria = ft.TextField(
            label="Nome da Categoria",
            color="#2995d4",
            height=45,
            width=250,
            border_radius=20,
            border_width=2,
            border_color="#2995d4"
        )

        btn_salvar = ft.Button(
            content="Incluir",
            on_click=self.adicionar
        )

        linha_cavar = ft.Row(
            controls=[self.escolher_categoria, btn_salvar],
            alignment="center"
        )

        container_cadastro = ft.Container(
            content=linha_cavar,
            bgcolor="#d9dceeff",
            height=70,
            width=400,
            border_radius=20,
            padding=10
        )

        sub_frase = ft.Text(
            value="Categorias Existentes",
            size=18,
            weight=ft.FontWeight.BOLD,
            color="#2995d4"
        )

        
        self.lista_categorias = ft.Column(
            controls=[],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=8,
            scroll=ft.ScrollMode.AUTO,
            height=200
        )

        self.controls = [
            title,
            container_cadastro,
            sub_frase,
            self.lista_categorias
        ]

    def adicionar(self, e):
        nome_categoria = self.escolher_categoria.value
        usuario = self.page.session.store.get("usuario_logado")

        if not nome_categoria or nome_categoria.strip() == "":
            self.page.show_dialog(
                ft.SnackBar(
                    content="Preencha o nome da categoria para continuar!",
                    bgcolor="#dfaccb"
                )
            )
            return

        cod_categoria = Categoria.adicionar(nome_categoria)

        if cod_categoria:
           
            novo_item = ft.Container(
                content=ft.Text(
                    value=nome_categoria.strip(),
                    color="#2995d4",
                    size=16,
                    weight=ft.FontWeight.W_500
                ),
                bgcolor="#d9dceeff",
                width=400,
                height=45,
                border_radius=15,
                padding=ft.padding.symmetric(horizontal=15, vertical=10),
                alignment=ft.alignment.center_left
            )

            
            self.lista_categorias.controls.append(novo_item)

            self.page.show_dialog(
                ft.SnackBar(
                    content="Categoria incluída com sucesso!",
                    bgcolor="#12a102"
                )
            )
            self.escolher_categoria.value = ""
            self.page.update()
        else:
            self.page.show_dialog(
                ft.SnackBar(
                    content="Erro ao cadastrar categoria!",
                    bgcolor="#a10202"
                )
            )

    def ir_para_despesa(self, e):
        if self.categoria_selecionada is None:
            self.page.show_dialog(
                ft.SnackBar(
                    content="Selecione uma categoria para continuar!",
                    bgcolor="#dfaccb"
                )
            )
            return

        self.page.navigate("/despesas")
