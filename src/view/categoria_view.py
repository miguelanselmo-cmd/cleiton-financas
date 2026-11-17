import flet as ft
from src.model.usuario_model import Usuario
from src.model.categoria_model import Categoria


class CategoriaView(ft.View):
    def __init__(self, pg: ft.Page):
        super().__init__()

        self.pg = pg
        self.bgcolor ="#d5dce5"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.lista_categorias = []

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

        

        coluna_lista = ft.Column(controls=self.lista_categorias,
                                 expand=True,
                                 scroll=ft.ScrollMode.AUTO,
                                 width=400)


        self.controls = [
            title,
            container_cadastro,
            sub_frase,
            coluna_lista]

    def cadastar_categoria(self):
        nome_categoria = self.escolher_categoria.value

        resultado = Categoria().adicionar(tipo=nome_categoria, login=self.usuario)
        if resultado:
            self.page.show_dialog(ft.SnackBar(content="Categoria incluída com sucesso!",
                                              bgcolor="#12a102"))
        else:
            self.page.show_dialog(ft.SnackBar(content="Erro ao cadastrar categoria!",
                                              bgcolor="#a10202"))
            
        self.lista_categorias.clear()
        self.atualizar_lista()
            
    def atualizar_lista(self):
        categorias = Categoria().pegar(self.usuario)

        for categoria in categorias:
            nome_categoria = categoria.get("tipo")
            texto = ft.Row(controls=[ft.TextField(value=nome_categoria),
                                     ft.Button(icon=ft.Icons.DELETE_FOREVER, on_click=self.excluir_lista)])
            self.lista_categorias.append(texto)
        
            self.pg.update()

    def excluir_lista(self):
        lista = self.lista_categorias.value
        Categoria.excluir(lista,self.usuario)