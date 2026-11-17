import flet as ft
from src.model.usuario_model import Usuario
from src.model.categoria_model import Categoria


class CategoriaView(ft.View):
    def __init__(self, pg: ft.Page):
        super().__init__()

        self.bgcolor ="#d5dce5"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        self.usuario = pg.session.store.get("usuario_logado")
        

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
            on_click=self.cadastar_categoria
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

        
        self.lista_categorias = ft.Text(value="Categorias Cadastradas")

        coluna_lista = ft.Column(controls=self.lista_categorias)

        self.atualizar_lista()

        self.controls = [
            title,
            container_cadastro,
            sub_frase,
            coluna_lista]

    def cadastar_categoria(self):
        nome_categoria = self.escolher_categoria.value

        resultado = Categoria().adicionar(nome_categoria, self.usuario)
        if resultado:
            self.page.show_dialog(ft.SnackBar(content="Categoria incluída com sucesso!",
                                              bgcolor="#12a102"))
            self.escolher_categoria.value = ""
            self.page.update()
        else:
            self.page.show_dialog(ft.SnackBar(content="Erro ao cadastrar categoria!",
                                              bgcolor="#a10202"))
        self.atualizar_lista()
            
    def atualizar_lista(self):
        categorias = Categoria().pegar(self.usuario)

        for categoria in categorias:
            nome_categoria = categoria.get("tipo")
            texto = ft.Text(value=nome_categoria)
            self.lista_categorias.append(texto)
        
            self.page.update()

        self.page.navigate("/despesas")
