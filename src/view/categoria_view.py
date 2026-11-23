import flet as ft
from src.model.usuario_model import Usuario
from src.model.categoria_model import Categoria


class CategoriaView(ft.View):
    def __init__(self, pg: ft.Page):
        super().__init__()

        self.pg = pg
        self.bgcolor ="#381E38"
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
            color="#EDE8E2"
        )

        self.escolher_categoria = ft.TextField(
            label="Nome da Categoria",
            color="#381E38",
            label_style=ft.TextStyle(color="#381E38"),
            height=45,
            width=250,
            border_radius=20,
            border_width=2,
            border_color="#381E38",
            focused_border_color="#B5945B"
        )

        btn_salvar = ft.Button(
            content="Incluir",
            bgcolor="#B5945B",
            color="#381E38",
            on_click=self.cadastar_categoria
        )


        linha_cavar = ft.Row(
            controls=[self.escolher_categoria, btn_salvar],
            alignment="center"
        )

        container_cadastro = ft.Container(
            content=linha_cavar,
            bgcolor="#EDE8E2",
            height=70,
            width=400,
            border_radius=20,
            padding=10
        )

        sub_frase = ft.Text(
            value="Categorias Existentes",
            size=18,
            weight=ft.FontWeight.BOLD,
            color="#EDE8E2"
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
        
        self.atualizar_lista()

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
        self.lista_categorias.clear()
        categorias = Categoria().pegar(self.usuario)

        for categoria in categorias:
            nome_categoria = categoria.get("tipo")
            texto = ft.Row(controls=[ft.TextField(value=nome_categoria,
                                                  color="#EDE8E2",
                                                  border_color="#EDE8E2",
                                                  focused_border_color="#B5945B"),
                                     ft.Button(icon=ft.Icons.DELETE_FOREVER,
                                               bgcolor="#B5945B",
                                               icon_color="#381E38",
                                               key=categoria.get("id_categoria"),
                                               on_click=self.excluir_categoria)])
            self.lista_categorias.append(texto)
        
            self.pg.update()

    def excluir_categoria(self, btn_excluir):
        #pega o id_categoria que esta no botão (KEY)
        id_categoria =btn_excluir.control.key

        #excluindo a categoria
        Categoria().excluir(id_categoria)

        #atualiza a lista quando a categoria é apagada
        self.atualizar_lista()
