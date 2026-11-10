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

        lista_incluir = []

        title = ft.Text(
            value="Cadastrar Categoria",
            size=25,
            color="#2995d4")

        escolher_categoria = ft.TextField(label="Nome da Categoria",
                                          color="#2995d4")

        btn_salvar = ft.Button(content="Salvar")

        linha_cavar = ft.Row(controls=[escolher_categoria,btn_salvar],
                             alignment="center")

        sub_frase = ft.Text(value="Categorias Existentes")

        
        self.controls = [title,
                         linha_cavar,
                         sub_frase]

    def adicionar(self):
        cod_categoria = Categoria.adicionar(self.escolher_categoria.value)

        def ir_para_despesa(self):
            if self.categoria_selecionada is None:
                self.page.show_dialog(
                    ft.SnackBar(
                        content="Selecione uma categoria para continuar!",
                        bgcolor="#dfaccb"
                    )
                )
                return

            self.page.navigate("/despesas")
