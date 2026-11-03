import flet as ft

class CadastroUsuarioView(ft.View):
    def __init__(self,pg:ft.Page):
        super().__init__()

        title = ft.Text(value="Cdastro de Usuário")
        pg.controls